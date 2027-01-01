"""Tests for the bounded DEV-STORY-099 recovery command."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
import os
import re
import subprocess
import sys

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
        {"id": "BUG-SUB-137", "parent": "DEV-STORY-099", "type": "bug_subtask", "status": "Closed"},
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
    def write_pending(_, metadata, __, *, missing_prior=False):
        path.write_bytes(str(metadata).encode())
        state.update(metadata)

    monkeypatch.setattr(recovery, "_write_pending_atomically", write_pending)
    monkeypatch.setattr(recovery, "create_comment", lambda *args: None)
    comments = {
        "20261220-141119-@qa-engineer": {"author": "qa-engineer", "text": "already Resolved"},
        "20261220-141217-@project-manager": {"author": "project-manager", "text": "from QA to Resolved"},
        "20261220-150852-@tech-lead": {"author": "tech-lead", "text": "Prior status: Resolved"},
    }
    monkeypatch.setattr(recovery, "get_comment", lambda _, comment_id: comments[comment_id])
    return state, rows, links, tickets, path


def _recover() -> None:
    recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "QA closed before release", "python-developer")


@pytest.fixture()
def resolved_recovery_context(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """Model the exact post-stale-engine story without production tracker writes."""
    from contextlib import nullcontext

    original = b"---\r\nid: DEV-STORY-099\r\nstatus: Resolved\r\nprior_status: \r\n---\r\nBody status: Resolved\r\n"
    path = tmp_path / "story.md"
    path.write_bytes(original)
    rows = [{"id": "DEV-STORY-099", "type": "dev_story", "status": "Resolved"}]
    for ticket_id, (kind, status) in recovery._RESOLVED_RECOVERY_CHILDREN.items():
        rows.append({"id": ticket_id, "type": kind, "status": status, "parent": "DEV-STORY-099"})
    links = [{"link_type": "Question", "source_ticket": "QUESTION-256", "target_ticket": "DEV-STORY-099"}]
    tickets = {row["id"]: dict(row) for row in rows}
    comments = {key: {"author": author, "text": phrase} for key, (author, phrase) in recovery._RESOLVED_RECOVERY_HISTORY.items()}
    monkeypatch.setattr(recovery, "interprocess_lock", lambda _: nullcontext())
    monkeypatch.setattr(recovery, "_verify_resolved_recovery_engine", lambda: None)
    monkeypatch.setattr(recovery, "get_ticket", lambda ticket_id: dict(tickets[ticket_id]))
    monkeypatch.setattr(recovery, "parse_ticket_file", lambda _: ({"prior_status": ""}, "Body"))
    monkeypatch.setattr(recovery, "read_index", lambda: [dict(row) for row in rows])
    monkeypatch.setattr(recovery, "read_link_index", lambda: [dict(link) for link in links])
    monkeypatch.setattr(recovery, "get_comment", lambda _, comment_id: dict(comments[comment_id]))
    monkeypatch.setattr(recovery, "create_comment", lambda *args: None)
    monkeypatch.setattr(recovery, "ticket_file_path", lambda _: path)
    monkeypatch.setattr(recovery, "get_paths", lambda: SimpleNamespace(tracker_root=tmp_path / ".ept" / "tracker"))

    def write_index(changed):
        rows[:] = [dict(row) for row in changed]

    monkeypatch.setattr(recovery, "write_index", write_index)
    original_get = recovery.get_ticket

    def get_ticket(ticket_id):
        item = original_get(ticket_id)
        if ticket_id == "DEV-STORY-099" and b"status: Deployment" in path.read_bytes():
            item["status"] = "Deployment"
        return item

    monkeypatch.setattr(recovery, "get_ticket", get_ticket)
    return rows, links, tickets, comments, path, original


def test_resolved_recovery_exact_status_and_repeat_denial(resolved_recovery_context):
    rows, _, _, _, path, original = resolved_recovery_context
    recovery.recover_resolved_dev_story_099("DEV-STORY-099", "reviewed stale-engine witness", "python-developer")
    assert path.read_bytes() == original.replace(b"status: Resolved\r\n", b"status: Deployment\r\n", 1)
    assert rows[0]["status"] == "Deployment"
    with pytest.raises(ValidationError, match="requires DEV-STORY-099 Resolved"):
        recovery.recover_resolved_dev_story_099("DEV-STORY-099", "repeat", "python-developer")


@pytest.mark.parametrize("drift", ["child", "inventory", "block", "question", "history", "status"])
def test_resolved_recovery_rejects_mismatched_state(resolved_recovery_context, drift):
    rows, links, tickets, comments, path, original = resolved_recovery_context
    if drift == "child":
        tickets["TESTEXEC-089"]["status"] = "Open"
    elif drift == "inventory":
        rows.append({"id": "WORK-999", "parent": "DEV-STORY-099", "type": "workitem", "status": "Open"})
    elif drift == "block":
        links.append({"link_type": "Blocks", "source_ticket": "QUESTION-256", "target_ticket": "DEV-STORY-099"})
    elif drift == "question":
        links[0]["source_ticket"] = "QUESTION-999"
    elif drift == "history":
        comments["20261228-235021-@system"]["text"] = "different transition"
    elif drift == "status":
        tickets["DEV-STORY-099"]["status"] = "QA"
    with pytest.raises(ValidationError):
        recovery.recover_resolved_dev_story_099("DEV-STORY-099", "test", "python-developer")
    assert path.read_bytes() == original
    assert rows[0]["status"] == "Resolved"


def test_resolved_recovery_rechecks_after_audit(resolved_recovery_context, monkeypatch):
    rows, links, _, _, path, original = resolved_recovery_context
    monkeypatch.setattr(recovery, "create_comment", lambda *args: links.append({"link_type": "Blocks", "source_ticket": "BUG-999", "target_ticket": "DEV-STORY-099"}))
    with pytest.raises(ValidationError, match="no incoming Blocks"):
        recovery.recover_resolved_dev_story_099("DEV-STORY-099", "test", "python-developer")
    assert path.read_bytes() == original
    assert rows[0]["status"] == "Resolved"


def test_resolved_recovery_rolls_back_index_on_write_failure(resolved_recovery_context, monkeypatch):
    rows, _, _, _, path, original = resolved_recovery_context
    monkeypatch.setattr(recovery, "_write_resolved_status_atomically", lambda *_: (_ for _ in ()).throw(OSError("write failed")))
    with pytest.raises(OSError, match="write failed"):
        recovery.recover_resolved_dev_story_099("DEV-STORY-099", "test", "python-developer")
    assert path.read_bytes() == original
    assert rows[0]["status"] == "Resolved"


def test_resolved_recovery_denies_intervening_ticket_byte_change(resolved_recovery_context, monkeypatch):
    rows, _, _, _, path, original = resolved_recovery_context
    real_write_index = recovery.write_index

    def drift_after_audit(changed):
        real_write_index(changed)
        if changed[0]["status"] == "Deployment":
            path.write_bytes(path.read_bytes() + b"changed")

    monkeypatch.setattr(recovery, "write_index", drift_after_audit)
    with pytest.raises(ValidationError, match="ticket bytes changed"):
        recovery.recover_resolved_dev_story_099("DEV-STORY-099", "test", "python-developer")
    assert path.read_bytes() == original + b"changed"
    assert rows[0]["status"] == "Resolved"


def test_resolved_recovery_requires_merged_engine(monkeypatch, tmp_path):
    monkeypatch.setattr(recovery, "__file__", str(tmp_path / "recovery.py"))
    (tmp_path / "automations.py").write_bytes(b"stale engine")
    (tmp_path / "tickets.py").write_bytes(b"stale engine")
    with pytest.raises(ValidationError, match="requires merged tracker engine"):
        recovery._verify_resolved_recovery_engine()


def test_resolved_recovery_cli_contract():
    from tracker.argument_parser import build_argument_parser

    parser, _ = build_argument_parser()
    parsed = parser.parse_args(["recover-resolved-stage", "DEV-STORY-099", "--reason", "reviewed", "--author", "python-developer"])
    assert (parsed.command, parsed.ticket_id, parsed.reason, parsed.author) == (
        "recover-resolved-stage", "DEV-STORY-099", "reviewed", "python-developer"
    )


_REVIEW_COMMIT = "a" * 40
_REVIEW_IDS = ("20270101-220000-@tech-lead", "20270101-220001-@qa-engineer")


@pytest.fixture()
def closed_question_context(resolved_recovery_context, monkeypatch, tmp_path):
    """Advance the isolated prior fixture to the second incident state."""
    rows, links, tickets, comments, path, original = resolved_recovery_context
    for ticket_id, status in (("QUESTION-256", "Closed"), ("BUG-SUB-137", "Closed")):
        next(row for row in rows if row["id"] == ticket_id)["status"] = status
        tickets[ticket_id]["status"] = status
    bug = {"id": "BUG-SUB-139", "type": "bug_subtask", "status": "In Progress", "parent": "DEV-STORY-099"}
    rows.append(dict(bug))
    tickets[bug["id"]] = dict(bug)
    links[0]["link_id"] = "LINK-02887"
    comments.update({key: {"author": actor, "text": phrase}
                     for key, (actor, phrase) in recovery._CLOSED_QUESTION_HISTORY.items()})
    review_paths = {}
    for comment_id, actor in zip(_REVIEW_IDS, ("tech-lead", "qa-engineer")):
        text = f"Verdict: PASS\nCommit: {_REVIEW_COMMIT}"
        comments[comment_id] = {"author": actor, "text": text}
        review_paths[comment_id] = tmp_path / f"{comment_id}.md"
        review_paths[comment_id].write_text(text, encoding="utf-8")
    monkeypatch.setattr(recovery, "_recovery_commit", lambda: _REVIEW_COMMIT)
    monkeypatch.setattr(recovery, "_comment_file_path", lambda _, comment_id: review_paths[comment_id])
    return rows, links, tickets, comments, path, original


def _recover_closed_question():
    recovery.recover_closed_question_dev_story_099(
        "DEV-STORY-099", "reviewed second incident", "python-developer", *_REVIEW_IDS
    )


def test_closed_question_recovery_exact_status_and_repeat_denial(closed_question_context):
    rows, _, _, _, path, original = closed_question_context
    _recover_closed_question()
    assert path.read_bytes() == original.replace(b"status: Resolved\r\n", b"status: Deployment\r\n", 1)
    assert rows[0]["status"] == "Deployment"
    with pytest.raises(ValidationError, match="requires DEV-STORY-099 Resolved"):
        _recover_closed_question()


@pytest.mark.parametrize("drift", ["bug", "devops", "inventory", "block", "link", "history", "status"])
def test_closed_question_recovery_denies_changed_state(closed_question_context, drift):
    rows, links, tickets, comments, path, original = closed_question_context
    if drift == "bug":
        tickets["BUG-SUB-139"]["status"] = "Closed"
    elif drift == "devops":
        tickets["DEVOPS-056"]["status"] = "Closed"
    elif drift == "inventory":
        rows.append({"id": "BUG-SUB-999", "parent": "DEV-STORY-099", "type": "bug_subtask", "status": "Open"})
    elif drift == "block":
        links.append({"link_type": "Blocks", "source_ticket": "BUG-999", "target_ticket": "DEV-STORY-099"})
    elif drift == "link":
        links[0]["source_ticket"] = "QUESTION-999"
    elif drift == "history":
        comments["20270101-212200-@system"]["text"] = "status=Deployment"
    else:
        tickets["DEV-STORY-099"]["status"] = "Deployment"
    with pytest.raises(ValidationError):
        _recover_closed_question()
    assert path.read_bytes() == original
    assert rows[0]["status"] == "Resolved"


def test_closed_question_recovery_rechecks_engine_and_intervening_edit(closed_question_context, monkeypatch):
    rows, links, _, _, path, original = closed_question_context
    calls = 0

    def check_engine():
        nonlocal calls
        calls += 1
        if calls == 2:
            raise ValidationError("engine changed")

    monkeypatch.setattr(recovery, "_verify_resolved_recovery_engine", check_engine)
    with pytest.raises(ValidationError, match="engine changed"):
        _recover_closed_question()
    assert path.read_bytes() == original and rows[0]["status"] == "Resolved"

    monkeypatch.setattr(recovery, "_verify_resolved_recovery_engine", lambda: None)
    monkeypatch.setattr(recovery, "create_comment", lambda *args: links.append(
        {"link_type": "Blocks", "source_ticket": "BUG-999", "target_ticket": "DEV-STORY-099"}))
    with pytest.raises(ValidationError, match="no incoming Blocks"):
        _recover_closed_question()
    assert path.read_bytes() == original and rows[0]["status"] == "Resolved"


@pytest.mark.parametrize("drift", ["actor", "verdict", "commit", "duplicate", "same_id"])
def test_closed_question_recovery_denies_bad_review(closed_question_context, drift):
    rows, _, _, comments, path, original = closed_question_context
    lead, qa = _REVIEW_IDS
    if drift == "actor":
        comments[lead]["author"] = "qa-engineer"
    elif drift == "verdict":
        comments[qa]["text"] = f"Verdict: FAIL\nCommit: {_REVIEW_COMMIT}"
    elif drift == "commit":
        comments[lead]["text"] = f"Verdict: PASS\nCommit: {'b' * 40}"
    elif drift == "duplicate":
        comments[lead]["text"] += "\nVerdict: PASS"
    with pytest.raises(ValidationError, match="review"):
        recovery.recover_closed_question_dev_story_099(
            "DEV-STORY-099", "test", "python-developer", lead, lead if drift == "same_id" else qa
        )
    assert path.read_bytes() == original and rows[0]["status"] == "Resolved"


def test_closed_question_recovery_denies_review_byte_change(closed_question_context, monkeypatch):
    rows, _, _, _, path, original = closed_question_context
    review_path = recovery._comment_file_path("BUG-SUB-139", _REVIEW_IDS[0])
    monkeypatch.setattr(recovery, "create_comment", lambda *args: review_path.write_bytes(review_path.read_bytes() + b"\nchanged"))
    with pytest.raises(ValidationError, match="review changed"):
        _recover_closed_question()
    assert path.read_bytes() == original and rows[0]["status"] == "Resolved"


def test_closed_question_recovery_denies_review_change_during_parse(closed_question_context, monkeypatch):
    rows, _, _, _, path, original = closed_question_context
    review_path = recovery._comment_file_path("BUG-SUB-139", _REVIEW_IDS[0])
    get_comment = recovery.get_comment

    def changed_comment(ticket_id, comment_id):
        value = get_comment(ticket_id, comment_id)
        if comment_id == _REVIEW_IDS[0]:
            review_path.write_bytes(review_path.read_bytes() + b"\nchanged")
        return value

    monkeypatch.setattr(recovery, "get_comment", changed_comment)
    with pytest.raises(ValidationError, match="review changed"):
        _recover_closed_question()
    assert path.read_bytes() == original and rows[0]["status"] == "Resolved"


def test_closed_question_recovery_cli_contract():
    from tracker.argument_parser import build_argument_parser

    parser, _ = build_argument_parser()
    parsed = parser.parse_args(["recover-closed-question-stage", "DEV-STORY-099", "--reason", "reviewed", "--author", "python-developer",
                                "--tech-lead-review-id", _REVIEW_IDS[0], "--qa-review-id", _REVIEW_IDS[1]])
    assert (parsed.command, parsed.ticket_id, parsed.reason, parsed.author, parsed.tech_lead_review_id, parsed.qa_review_id) == (
        "recover-closed-question-stage", "DEV-STORY-099", "reviewed", "python-developer", *_REVIEW_IDS
    )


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


@pytest.mark.parametrize("line", [b"", b"prior_status: \r\n", b"prior_status: ''\r\n", b'prior_status: ""\r\n'])
def test_missing_prior_writer_inserts_once_preserving_bytes(tmp_path, monkeypatch, line):
    ticket_file = tmp_path / "ticket.md"
    original = b"---\r\nstatus: Blocked\r\n" + line + b"custom: kept\r\n---\r\nBody\r\n"
    ticket_file.write_bytes(original)
    monkeypatch.setattr(recovery, "ticket_file_path", lambda _: ticket_file)
    monkeypatch.setattr(recovery, "get_paths", lambda: SimpleNamespace(tracker_root=tmp_path / ".ept" / "tracker"))
    recovery._write_pending_atomically({"id": "DEV-STORY-099"}, {}, "", missing_prior=True)
    result = ticket_file.read_bytes()
    assert result.count(b"prior_status: Deployment") == 1
    assert b"custom: kept\r\n---\r\nBody\r\n" in result


def test_missing_prior_writer_rejects_duplicate_field(tmp_path, monkeypatch):
    ticket_file = tmp_path / "ticket.md"
    original = b"---\r\nstatus: Blocked\r\nprior_status: ''\r\nprior_status: Resolved\r\n---\r\nBody\r\n"
    ticket_file.write_bytes(original)
    monkeypatch.setattr(recovery, "ticket_file_path", lambda _: ticket_file)
    with pytest.raises(ValidationError, match="one empty prior_status"):
        recovery._write_pending_atomically({"id": "DEV-STORY-099"}, {}, "", missing_prior=True)
    assert ticket_file.read_bytes() == original


def test_missing_prior_recovery_keeps_story_blocked(recovery_context):
    state, _, links, tickets, path = recovery_context
    state.pop("prior_status")
    recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "audited history", "tester", missing_prior=True)
    assert state["prior_status"] == "Deployment"
    assert tickets["DEV-STORY-099"]["status"] == "Blocked"
    assert links[0]["source_ticket"] == "QUESTION-256"
    assert b"'prior_status': 'Deployment'" in path.read_bytes()


def test_missing_prior_allows_recovery_bug_awaiting_live_witness(recovery_context):
    state, _, links, tickets, path = recovery_context
    state.pop("prior_status")
    tickets["BUG-SUB-137"]["status"] = "In Progress"
    recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "audited history", "tester", missing_prior=True)
    assert state["prior_status"] == "Deployment"
    assert tickets["DEV-STORY-099"]["status"] == "Blocked"
    assert links[0]["source_ticket"] == "QUESTION-256"
    assert b"'prior_status': 'Deployment'" in path.read_bytes()


def test_populated_prior_still_requires_recovery_bug_closed(recovery_context):
    _, _, _, tickets, path = recovery_context
    tickets["BUG-SUB-137"]["status"] = "In Progress"
    with pytest.raises(ValidationError, match="QA children Closed"):
        _recover()
    assert path.read_bytes() == b"original ticket bytes"


@pytest.mark.parametrize("status", ["Open", "Blocked", "Canceled"])
def test_missing_prior_denies_recovery_bug_wrong_status(recovery_context, status):
    state, _, _, tickets, path = recovery_context
    state.pop("prior_status")
    tickets["BUG-SUB-137"]["status"] = status
    with pytest.raises(ValidationError, match="QA children Closed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_denies_recovery_bug_wrong_parent(recovery_context):
    state, _, _, tickets, path = recovery_context
    state.pop("prior_status")
    tickets["BUG-SUB-137"]["parent"] = "DEV-STORY-100"
    with pytest.raises(ValidationError, match="QA children Closed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_denies_other_open_bug(recovery_context):
    state, rows, _, tickets, path = recovery_context
    state.pop("prior_status")
    other = {"id": "BUG-SUB-999", "parent": "DEV-STORY-099", "type": "bug_subtask", "status": "In Progress"}
    rows.append(other)
    tickets[other["id"]] = other
    with pytest.raises(ValidationError, match="QA children Closed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


@pytest.mark.parametrize("child_id", ["TESTCASE-099", "TESTEXEC-089"])
def test_missing_prior_denies_open_qa_child(recovery_context, child_id):
    state, _, _, tickets, path = recovery_context
    state.pop("prior_status")
    tickets[child_id]["status"] = "Open"
    with pytest.raises(ValidationError, match="QA children Closed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_rechecks_recovery_bug_after_attempt(recovery_context, monkeypatch):
    state, _, _, tickets, path = recovery_context
    state.pop("prior_status")
    tickets["BUG-SUB-137"]["status"] = "In Progress"
    monkeypatch.setattr(recovery, "create_comment", lambda *args: tickets["BUG-SUB-137"].update(status="Open"))
    with pytest.raises(ValidationError, match="state changed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


@pytest.mark.parametrize(
    "child_id,kind,status",
    [
        ("BUG-SUB-999", "bug_subtask", "In Progress"),
        ("DEVOPS-999", "devops", "Closed"),
    ],
)
def test_missing_prior_rechecks_new_child_after_attempt(recovery_context, monkeypatch, child_id, kind, status):
    state, rows, _, tickets, path = recovery_context
    state.pop("prior_status")
    tickets["BUG-SUB-137"]["status"] = "In Progress"

    def add_child(*args):
        child = {"id": child_id, "parent": "DEV-STORY-099", "type": kind, "status": status}
        rows.append(child)
        tickets[child_id] = child

    monkeypatch.setattr(recovery, "create_comment", add_child)
    with pytest.raises(ValidationError, match="state changed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_rejects_existing_prior(recovery_context):
    _, _, _, _, path = recovery_context
    with pytest.raises(ValidationError, match="absent or empty"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_rejects_unproven_history(recovery_context, monkeypatch):
    state, _, _, _, path = recovery_context
    state.pop("prior_status")
    monkeypatch.setattr(recovery, "get_comment", lambda *_: {"author": "qa-engineer", "text": "unrelated"})
    with pytest.raises(ValidationError, match="historical proof"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_rechecks_changed_history_after_attempt(recovery_context, monkeypatch):
    state, _, _, _, path = recovery_context
    state.pop("prior_status")
    comments = {
        "20261220-141119-@qa-engineer": {"author": "qa-engineer", "text": "already Resolved"},
        "20261220-141217-@project-manager": {"author": "project-manager", "text": "from QA to Resolved"},
        "20261220-150852-@tech-lead": {"author": "tech-lead", "text": "Prior status: Resolved"},
    }
    monkeypatch.setattr(recovery, "get_comment", lambda _, comment_id: comments[comment_id])
    monkeypatch.setattr(recovery, "create_comment", lambda *args: comments["20261220-150852-@tech-lead"].update(text="changed"))
    with pytest.raises(ValidationError, match="state changed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_rejects_other_active_blocker(recovery_context):
    state, _, links, tickets, path = recovery_context
    state.pop("prior_status")
    links.append({"link_type": "Blocks", "source_ticket": "QUESTION-999", "target_ticket": "DEV-STORY-099"})
    tickets["QUESTION-999"] = {"type": "question", "status": "Open", "parent": "DEV-STORY-099"}
    with pytest.raises(ValidationError, match="Active blocker"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_keeps_original_on_replace_failure(recovery_context, monkeypatch):
    state, _, _, _, path = recovery_context
    state.pop("prior_status")
    attempts = []
    monkeypatch.setattr(recovery, "create_comment", lambda *args: attempts.append(args))
    monkeypatch.setattr(recovery, "_write_pending_atomically", lambda *args, **kwargs: (_ for _ in ()).throw(OSError("replace failed")))
    with pytest.raises(OSError, match="replace failed"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert len(attempts) == 1 and attempts[0][2] == "Stage recovery attempt"
    assert path.read_bytes() == b"original ticket bytes"


def test_missing_prior_lost_response_rejects_retry(recovery_context, monkeypatch):
    state, _, _, _, path = recovery_context
    state.pop("prior_status")

    def replace_then_fail(_, metadata, __, *, missing_prior=False):
        assert missing_prior
        state.update(metadata)
        path.write_bytes(str(metadata).encode())
        raise OSError("response lost")

    monkeypatch.setattr(recovery, "_write_pending_atomically", replace_then_fail)
    with pytest.raises(OSError, match="response lost"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "reason", "tester", missing_prior=True)
    assert state["prior_status"] == "Deployment"
    with pytest.raises(ValidationError, match="absent or empty"):
        recovery.recover_dev_story_099("DEV-STORY-099", "Resolved", "Deployment", "repeat", "tester", missing_prior=True)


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


@pytest.mark.parametrize("prior_variant", ["populated", "absent", "empty"])
@pytest.mark.parametrize("restore_path", ["answer_then_remove", "remove_then_manual"])
def test_recover_stage_real_cli_on_isolated_tracker(auto_tracker_env, prior_variant, restore_path):
    """Exercise documented command, persisted readback and normal Question closure."""
    root = auto_tracker_env / ".ept" / "tracker"
    config_path = root / ".config" / ".workflow.yaml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    task = next(item for item in config["ticket_types"] if item["type"] == "task")
    workitem = next(item for item in config["ticket_types"] if item["type"] == "workitem")
    from copy import deepcopy

    story = deepcopy(task)
    story["type"] = "dev_story"
    story["statuses"] = {key: key for key in ["New", "Resolved", "Blocked", "Deployment"]}
    story["allowed_transitions"] = {
        "New": ["Resolved"], "Resolved": ["Blocked"],
        "Blocked": ["Deployment", "Resolved"], "Deployment": ["Resolved"],
    }
    story["automatic_transitions"] = [rule for rule in task["automatic_transitions"] if rule["rule"] in {"child_blocker_created", "all_blockers_cleared"}]
    story["automatic_transitions"].append({
        "rule": "all_children_reach_status", "source_status": "Deployment",
        "target_status": "Resolved", "child_filter": {"types": ["devops"]},
        "child_statuses": ["Closed", "Canceled"],
    })
    config["ticket_types"].append(story)
    for kind in ("testcase", "testexec", "devops", "bug_subtask"):
        item = deepcopy(workitem)
        item["type"] = kind
        item["statuses"] = {key: key for key in ["New", "In Progress", "Closed", "Canceled"]}
        item["allowed_transitions"] = {"New": ["In Progress", "Closed", "Canceled"], "In Progress": ["Closed"], "Closed": [], "Canceled": []}
        item["automatic_transitions"] = []
        config["ticket_types"].append(item)
    config["type_registry"].update({
        kind: {"id_prefix": prefix, "content_file": "ticket.md", "initial_status": "New"}
        for kind, prefix in [
            ("dev_story", "DEV-STORY"), ("testcase", "TESTCASE"),
            ("testexec", "TESTEXEC"), ("devops", "DEVOPS"), ("bug_subtask", "BUG-SUB")
        ]
    })
    next(field for field in config["fields"] if field["name"] == "type")["values"].extend(
        ["dev_story", "testcase", "testexec", "devops", "bug_subtask"]
    )
    config["link_types"].append({"type": "Question", "source_role": "Asks About", "target_role": "Has Question"})
    config_path.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    counters_path = root / ".config" / ".id-counters.yaml"
    counters = yaml.safe_load(counters_path.read_text(encoding="utf-8"))
    counters["counters"].update({"dev_story": 98, "question": 255, "testcase": 0, "testexec": 0, "devops": 0, "bug_subtask": 136})
    counters_path.write_text(yaml.safe_dump(counters), encoding="utf-8")

    cli = Path(__file__).resolve().parents[1] / "tracker_cli.py"
    env = {**os.environ, "EPT_TRACKER_ROOT_PATH": str(root)}

    def run(*args: str, expected: int = 0) -> str:
        result = subprocess.run([sys.executable, str(cli), *args], env=env, capture_output=True, text=True, timeout=15)
        assert result.returncode == expected, result.stdout + result.stderr
        return result.stdout + result.stderr

    story_id = run("create", "dev_story", "Story", "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
    assert story_id == "DEV-STORY-099"
    run("update", story_id, "--status", "Resolved", "--author", "tester")
    unrelated_id = run(
        "create", "dev_story", "Unrelated story", "--author", "tester"
    ).split("ticket_id: ")[1].splitlines()[0]
    assert "current_status: New" in run("get", unrelated_id, "--author", "tester")


    missing = prior_variant != "populated"
    qa_children = []
    for kind in ("testcase", "testexec"):
        child_id = run("create", kind, kind, "--parent", story_id, "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
        run("update", child_id, "--status", "Closed", "--author", "tester")
        qa_children.append(child_id)
    if missing:
        bug_id = run("create", "bug_subtask", "Recovery witness", "--parent", story_id, "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
        assert bug_id == "BUG-SUB-137"
        run("update", bug_id, "--status", "In Progress", "--author", "tester")
    devops_id = run("create", "devops", "Deployment", "--parent", story_id, "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
    run("update", devops_id, "--status", "Canceled", "--author", "tester")
    question_id = run("create", "question", "Recovery", "--parent", story_id, "--addressed-to", "pm", "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
    assert question_id == "QUESTION-256"
    run("update", question_id, "--status", "Open", "--author", "tester")
    run("link", "create", question_id, story_id, "Question", "--author", "tester")
    question_block = run("link", "create", question_id, story_id, "Blocks", "--author", "tester").split("Created link: ")[1].splitlines()[0]
    ticket_file = root / story_id / "ticket.md"
    if missing:
        original = ticket_file.read_bytes()
        if prior_variant == "absent":
            changed = re.sub(rb"(?m)^prior_status: Resolved\r?\n", b"", original)
        else:
            changed = original.replace(b"prior_status: Resolved", b"prior_status: ''")
        assert changed != original
        ticket_file.write_bytes(changed)
        comments_dir = root / story_id / "comments"
        comments_dir.mkdir(exist_ok=True)
        for comment_id, text in [
            ("20261220-141119-@qa-engineer", "already Resolved"),
            ("20261220-141217-@project-manager", "from QA to Resolved"),
            ("20261220-150852-@tech-lead", "Prior status: Resolved"),
        ]:
            (comments_dir / f"{comment_id}.md").write_text(
                "Subject: Historical status\nCreated: 2026-12-20\nUpdated: 2026-12-20\n---\n" + text + "\n",
                encoding="utf-8",
            )
    before = run("get", story_id, "--author", "tester")
    assert "current_status: Blocked" in before
    assert ("prior_status   : Resolved" in before) == (not missing)
    flags = ("--missing-prior",) if missing else ()
    if missing:
        other = run("create", "question", "Other blocker", "--parent", story_id, "--addressed-to", "pm", "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
        run("update", other, "--status", "Open", "--author", "tester")
        link = run("link", "create", other, story_id, "Blocks", "--author", "tester").split("Created link: ")[1].splitlines()[0]
        # AT-4 may save a new prior status when a second blocker is linked.
        # Restore the historical missing-prior condition in this isolated fixture.
        current = ticket_file.read_bytes()
        if prior_variant == "absent":
            ticket_file.write_bytes(re.sub(rb"(?m)^prior_status: [^\r\n]*\r?\n", b"", current))
        else:
            ticket_file.write_bytes(re.sub(rb"(?m)^prior_status: [^\r\n]*", b"prior_status: ''", current))
        denied = run("recover-stage", story_id, "--expected-status", "Resolved", "--target-status", "Deployment", "--reason", "blocked", "--author", "tester", *flags, expected=2)
        assert "Active blocker" in denied
        run("link", "remove", link, "--author", "tester")
    original = ticket_file.read_bytes()
    output = run("recover-stage", story_id, "--expected-status", "Resolved", "--target-status", "Deployment", "--reason", "QA completed before release", "--author", "tester", *flags)
    assert "pending restored status Deployment" in output
    after = run("get", story_id, "--author", "tester")
    assert "current_status: Blocked" in after and "prior_status   : Deployment" in after
    assert ticket_file.read_bytes() != original
    assert "Stage recovery attempt" in run("comment", "list", story_id, "--author", "tester")
    repeated = run("recover-stage", story_id, "--expected-status", "Resolved", "--target-status", "Deployment", "--reason", "repeat", "--author", "tester", *flags, expected=2)
    assert ("absent or empty" if missing else "stored prior is Deployment") in repeated
    if restore_path == "remove_then_manual":
        run("link", "remove", question_block, "--author", "tester")
        run("update", story_id, "--status", "Deployment", "--author", "tester")
        run("update", question_id, "--status", "Resolved", "--author", "tester")
    else:
        run("update", question_id, "--status", "Resolved", "--author", "tester")
        assert question_block in run("link", "list", story_id)
        run("link", "remove", question_block, "--author", "tester")
    assert "current_status: Deployment" in run("get", story_id, "--author", "tester")
    assert "prior_status   : Deployment" not in run("get", story_id, "--author", "tester")
    run("update", question_id, "--status", "Closed", "--author", "tester")
    assert "current_status: Deployment" in run("get", story_id, "--author", "tester")
    for child_id in qa_children:
        assert "current_status: Closed" in run("get", child_id, "--author", "tester")
    if missing:
        assert "current_status: In Progress" in run("get", bug_id, "--author", "tester")
    assert "current_status: Canceled" in run("get", devops_id, "--author", "tester")
    assert "current_status: New" in run("get", unrelated_id, "--author", "tester")

@pytest.mark.parametrize("closed_question", [False, True])
def test_recover_resolved_stage_real_cli_on_isolated_tracker(auto_tracker_env, closed_question):
    """Use actual CLI, isolated persisted tracker, and exact one-off inventory."""
    from copy import deepcopy

    root = auto_tracker_env / ".ept" / "tracker"
    config_path = root / ".config" / ".workflow.yaml"
    config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    task = next(item for item in config["ticket_types"] if item["type"] == "task")
    workitem = next(item for item in config["ticket_types"] if item["type"] == "workitem")
    story = deepcopy(task)
    story["type"] = "dev_story"
    story["statuses"] = {key: key for key in ["New", "Resolved", "Deployment"]}
    story["allowed_transitions"] = {"New": ["Resolved"], "Resolved": [], "Deployment": ["Resolved"]}
    story["automatic_transitions"] = []
    config["ticket_types"].append(story)
    for kind in {item[0] for item in recovery._RESOLVED_RECOVERY_CHILDREN.values()}:
        if kind == "question":
            continue
        item = deepcopy(workitem)
        item["type"] = kind
        item["statuses"] = {key: key for key in ["New", "In Progress", "Closed", "Canceled"]}
        item["allowed_transitions"] = {"New": ["In Progress", "Closed", "Canceled"], "In Progress": ["Closed"], "Closed": [], "Canceled": []}
        item["automatic_transitions"] = []
        config["ticket_types"].append(item)
    prefixes = {"design": "DESIGN", "development": "DEV", "unittest": "UNITTEST", "codereview": "CODEREVIEW", "testcase": "TESTCASE", "testexec": "TESTEXEC", "devops": "DEVOPS", "bug_subtask": "BUG-SUB"}
    config["type_registry"].update({kind: {"id_prefix": prefixes[kind], "content_file": "ticket.md", "initial_status": "New"} for kind in prefixes})
    config["type_registry"]["dev_story"] = {"id_prefix": "DEV-STORY", "content_file": "ticket.md", "initial_status": "New"}
    next(field for field in config["fields"] if field["name"] == "type")["values"].extend(
        ["dev_story", *{item[0] for item in recovery._RESOLVED_RECOVERY_CHILDREN.values()} - {"question"}]
    )
    config["link_types"].append({"type": "Question", "source_role": "Asks About", "target_role": "Has Question"})
    config_path.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")
    counters_path = root / ".config" / ".id-counters.yaml"
    counters = yaml.safe_load(counters_path.read_text(encoding="utf-8"))
    counters["counters"].update({"dev_story": 98, "design": 87, "development": 88, "unittest": 87, "codereview": 90, "testcase": 89, "testexec": 88, "devops": 55, "bug_subtask": 136, "question": 255})
    counters_path.write_text(yaml.safe_dump(counters, sort_keys=False), encoding="utf-8")

    cli = Path(__file__).resolve().parents[1] / "tracker_cli.py"
    env = {**os.environ, "EPT_TRACKER_ROOT_PATH": str(root)}

    def run(*args, expected=0):
        result = subprocess.run([sys.executable, str(cli), *args], env=env, capture_output=True, text=True, timeout=15)
        assert result.returncode == expected, result.stdout + result.stderr
        return result.stdout + result.stderr

    story_id = run("create", "dev_story", "Story", "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
    assert story_id == "DEV-STORY-099"
    run("update", story_id, "--status", "Resolved", "--author", "tester")
    unrelated_id = run("create", "dev_story", "Unrelated story", "--author", "tester").split("ticket_id: ")[1].splitlines()[0]
    expected_children = recovery._CLOSED_QUESTION_CHILDREN if closed_question else recovery._RESOLVED_RECOVERY_CHILDREN
    for wanted, (kind, status) in expected_children.items():
        if wanted == "BUG-SUB-139":
            gap = run("create", "bug_subtask", "Unrelated gap", "--parent", unrelated_id, "--author", "tester")
            assert "ticket_id: BUG-SUB-138" in gap
        if kind == "question":
            created = run("create", "question", wanted, "--parent", story_id, "--addressed-to", "pm", "--author", "tester")
        else:
            created = run("create", kind, wanted, "--parent", story_id, "--author", "tester")
        child_id = created.split("ticket_id: ")[1].splitlines()[0]
        assert child_id == wanted
        if status != "New":
            if kind == "question":
                run("update", child_id, "--status", "Open", "--author", "tester")
                if status == "Closed":
                    run("update", child_id, "--status", "Resolved", "--author", "tester")
            run("update", child_id, "--status", status, "--author", "tester")
    run("link", "create", "QUESTION-256", story_id, "Question", "--author", "tester")
    ticket_file = root / story_id / "ticket.md"
    original = ticket_file.read_bytes()
    expected_history = recovery._CLOSED_QUESTION_HISTORY if closed_question else recovery._RESOLVED_RECOVERY_HISTORY
    for comment_id, (actor, phrase) in expected_history.items():
        comments_dir = root / story_id / "comments"
        comments_dir.mkdir(exist_ok=True)
        (comments_dir / f"{comment_id}.md").write_text(
            f"Subject: Historical status\nCreated: 2026-12-28\nUpdated: 2026-12-28\n---\n{phrase}\n",
            encoding="utf-8",
        )
    command = "recover-closed-question-stage" if closed_question else "recover-resolved-stage"
    review_flags = ()
    if closed_question:
        commit = subprocess.run(["git", "-C", str(cli.parent), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        bug_comments_dir = root / story_id / "BUG-SUB-139" / "comments"
        bug_comments_dir.mkdir(exist_ok=True)
        for comment_id, actor in zip(_REVIEW_IDS, ("tech-lead", "qa-engineer")):
            (bug_comments_dir / f"{comment_id}.md").write_text(
                f"Subject: Recovery approval\nCreated: 2027-01-01\nUpdated: 2027-01-01\n---\nVerdict: PASS\nCommit: {commit}\n",
                encoding="utf-8",
            )
        review_flags = ("--tech-lead-review-id", _REVIEW_IDS[0], "--qa-review-id", _REVIEW_IDS[1])
    result = run(command, story_id, "--reason", "fixture witness", "--author", "tester", *review_flags)
    assert "Deployment; audited" in result
    assert "current_status: Deployment" in run("get", story_id, "--author", "tester")
    assert ticket_file.read_bytes() != original
    attempt = "Closed-question stage recovery attempt" if closed_question else "Resolved stage recovery attempt"
    assert attempt in run("comment", "list", story_id, "--author", "tester")
    assert "requires DEV-STORY-099 Resolved" in run(command, story_id, "--reason", "repeat", "--author", "tester", *review_flags, expected=2)
    for wanted, (kind, status) in expected_children.items():
        assert f"current_status: {status}" in run("get", wanted, "--author", "tester")
    assert "current_status: New" in run("get", unrelated_id, "--author", "tester")
