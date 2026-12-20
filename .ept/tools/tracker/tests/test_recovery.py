"""Tests for the bounded DEV-STORY-099 recovery command."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

from tracker import recovery
from tracker.exceptions import ValidationError


@pytest.fixture()
def recovery_context(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """Provide isolated ticket state without reading production tracker data."""
    from contextlib import nullcontext

    state = {"prior_status": "Resolved", "status": "Blocked"}
    path = tmp_path / "ticket.md"
    path.write_bytes(b"original ticket bytes")
    rows = [
        {"id": "TESTCASE-099", "parent": "DEV-STORY-099", "type": "testcase", "status": "Closed"},
        {"id": "TESTEXEC-089", "parent": "DEV-STORY-099", "type": "testexec", "status": "Closed"},
        {"id": "DEVOPS-056", "parent": "DEV-STORY-099", "type": "devops", "status": "Canceled"},
    ]
    links = [
        {"link_type": "Blocks", "source_ticket": "QUESTION-256", "target_ticket": "DEV-STORY-099"},
        {"link_type": "Question", "source_ticket": "QUESTION-256", "target_ticket": "DEV-STORY-099"},
    ]
    tickets = {
        "DEV-STORY-099": {"id": "DEV-STORY-099", "type": "dev_story", "status": "Blocked"},
        "QUESTION-256": {"id": "QUESTION-256", "type": "question", "status": "In Progress", "parent": "DEV-STORY-099"},
    }
    tickets.update({row["id"]: row for row in rows})
    monkeypatch.setattr(recovery, "interprocess_lock", lambda _: nullcontext())
    monkeypatch.setattr(recovery, "get_ticket", tickets.__getitem__)
    monkeypatch.setattr(recovery, "read_index", lambda: rows)
    monkeypatch.setattr(recovery, "read_link_index", lambda: links)
    monkeypatch.setattr(recovery, "ticket_file_path", lambda _: path)
    monkeypatch.setattr(recovery, "parse_ticket_file", lambda _: (dict(state), "body"))
    def write_pending(_, metadata, __):
        path.write_bytes(str(metadata).encode())
        state.update(metadata)

    monkeypatch.setattr(recovery, "_write_pending_atomically", write_pending)
    monkeypatch.setattr(recovery, "create_comment", lambda *args: None)
    return state, rows, links, tickets, path


def _recover() -> None:
    recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "QA closed before release", "python-developer")


def test_recovery_keeps_blocked_and_rebases_prior_status(recovery_context):
    _, _, links, tickets, path = recovery_context
    _recover()
    assert tickets["DEV-STORY-099"]["status"] == "Blocked"
    assert links[0]["source_ticket"] == "QUESTION-256"
    assert b"'prior_status': 'Deployment'" in path.read_bytes()


def test_cli_get_reports_persisted_pending_target(recovery_context, monkeypatch, capsys):
    from argparse import Namespace
    from tracker.handlers import ticket_handlers

    state, _, _, _, _ = recovery_context
    _recover()
    monkeypatch.setattr(ticket_handlers, "get_ticket_with_content", lambda _: {
        "id": "DEV-STORY-099", "type": "dev_story", "status": "Blocked", "content": "body"
    })
    monkeypatch.setattr(ticket_handlers, "build_status_context", lambda *args: {})
    monkeypatch.setattr(ticket_handlers, "parse_ticket_file", lambda _: (dict(state), "body"))
    ticket_handlers.handle_get(Namespace(ticket_id="DEV-STORY-099"))
    assert "prior_status   : Deployment" in capsys.readouterr().out


def test_atomic_writer_preserves_all_other_ticket_bytes(tmp_path, monkeypatch):
    ticket_file = tmp_path / "ticket.md"
    original = (
        b"---\r\nid: DEV-STORY-099\r\ntype: dev_story\r\n"
        b"parent: FEATURE-015\r\nstatus: Blocked\r\nprior_status: Resolved\r\n"
        b"custom_field: keep me\r\n---\r\n\r\n# Original body\r\n\r\nNo release.\r\n"
    )
    ticket_file.write_bytes(original)
    monkeypatch.setattr(recovery, "ticket_file_path", lambda _: ticket_file)
    monkeypatch.setattr(recovery, "get_paths", lambda: SimpleNamespace(tracker_root=tmp_path / ".ept" / "tracker"))
    recovery._write_pending_atomically({"id": "DEV-STORY-099"}, {}, "")
    result = ticket_file.read_bytes()
    assert result == original.replace(b"prior_status: Resolved", b"prior_status: Deployment")
    frontmatter = yaml.safe_load(result.split(b"---")[1])
    assert frontmatter["parent"] == "FEATURE-015"
    assert frontmatter["status"] == "Blocked"
    assert frontmatter["custom_field"] == "keep me"


def test_recovery_allows_no_devops_child(recovery_context):
    _, rows, _, _, path = recovery_context
    rows[:] = [row for row in rows if row["type"] != "devops"]
    _recover()
    assert b"'prior_status': 'Deployment'" in path.read_bytes()


@pytest.mark.parametrize("expected,target", [("QA", "Deployment"), ("Resolved", "Closed")])
def test_recovery_denies_wrong_transition(recovery_context, expected, target):
    _, _, _, _, path = recovery_context
    with pytest.raises(ValidationError):
        recovery.recover_dev_story_099("DEV-STORY-099", expected, target, "reason", "tester")
    assert path.read_bytes() == b"original ticket bytes"


def test_recovery_denies_wrong_prior_status(recovery_context):
    state, _, _, _, path = recovery_context
    state["prior_status"] = "QA"
    with pytest.raises(ValidationError):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


@pytest.mark.parametrize("child_id,status", [("DEVOPS-056", "Closed"), ("TESTEXEC-089", "Open")])
def test_recovery_denies_ineligible_child(recovery_context, child_id, status):
    _, rows, _, _, path = recovery_context
    next(row for row in rows if row["id"] == child_id)["status"] = status
    with pytest.raises(ValidationError):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


def test_recovery_denies_other_active_blocker(recovery_context):
    _, _, links, tickets, path = recovery_context
    links.append({"link_type": "Blocks", "source_ticket": "QUESTION-999", "target_ticket": "DEV-STORY-099"})
    tickets["QUESTION-999"] = {"type": "question", "status": "Open", "parent": "DEV-STORY-099"}
    with pytest.raises(ValidationError):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


def test_recovery_denies_missing_question_link(recovery_context):
    _, _, links, _, path = recovery_context
    links.pop()
    with pytest.raises(ValidationError, match="Question link"):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


def test_recovery_denies_repeat(recovery_context):
    state, _, _, _, path = recovery_context
    state["prior_status"] = "Deployment"
    with pytest.raises(ValidationError, match="stored prior is Deployment"):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


@pytest.mark.parametrize("mutation", ["status", "prior", "link", "qa", "question"])
def test_recovery_rechecks_after_attempt_comment(recovery_context, monkeypatch, mutation):
    state, rows, links, tickets, path = recovery_context

    def mutate_after_audit(*args):
        if mutation == "status":
            tickets["DEV-STORY-099"]["status"] = "Deployment"
        elif mutation == "prior":
            state["prior_status"] = "QA"
        elif mutation == "link":
            links.pop()
        elif mutation == "qa":
            tickets["TESTEXEC-089"]["status"] = "Open"
        else:
            tickets["QUESTION-256"]["status"] = "Closed"

    monkeypatch.setattr(recovery, "create_comment", mutate_after_audit)
    with pytest.raises(ValidationError, match="state changed"):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


def test_recovery_rolls_back_comment_failure(recovery_context, monkeypatch):
    _, _, _, _, path = recovery_context
    monkeypatch.setattr(recovery, "create_comment", lambda *args: (_ for _ in ()).throw(OSError("injected")))
    with pytest.raises(OSError, match="injected"):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


def test_recovery_keeps_original_on_replace_failure(recovery_context, monkeypatch):
    _, _, _, _, path = recovery_context
    monkeypatch.setattr(recovery, "_write_pending_atomically", lambda *args: (_ for _ in ()).throw(OSError("replace failed")))
    with pytest.raises(OSError, match="replace failed"):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


def test_lost_response_after_replace_has_pending_readback(recovery_context, monkeypatch):
    state, _, _, _, path = recovery_context

    def replace_then_fail(_, metadata, __):
        state.update(metadata)
        path.write_bytes(str(metadata).encode())
        raise OSError("response lost")

    monkeypatch.setattr(recovery, "_write_pending_atomically", replace_then_fail)
    with pytest.raises(OSError, match="response lost"):
        _recover()
    assert state["prior_status"] == "Deployment"
    with pytest.raises(ValidationError, match="stored prior is Deployment"):
        _recover()
