"""Narrow audited recovery for the DEV-STORY-099 premature stage transition."""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import tempfile
from pathlib import Path

from .comments import _comment_file_path, create_comment, get_comment
from .config import get_paths
from .exceptions import ValidationError
from .index import get_ticket, interprocess_lock, read_index, read_link_index, write_index
from .tickets import parse_ticket_file, ticket_file_path


def _qa_children_eligible(qa: list[dict[str, str]], ticket_id: str, *, missing_prior: bool) -> bool:
    """Check closed QA children, allowing only the live recovery defect to await its witness."""
    if not qa:
        return False
    recovery_bug = [row for row in qa if row["id"] == "BUG-SUB-137"]
    if missing_prior and len(recovery_bug) != 1:
        return False
    for row in qa:
        child = get_ticket(row["id"])
        if missing_prior and row["id"] == "BUG-SUB-137":
            if (
                row["type"] != "bug_subtask"
                or row.get("parent") != ticket_id
                or child.get("type") != "bug_subtask"
                or child.get("parent") != ticket_id
                or child["status"] not in {"In Progress", "Resolved", "Closed"}
            ):
                return False
        elif child["status"] != "Closed":
            return False
    return True


def _write_pending_atomically(ticket: dict[str, str], _metadata: dict[str, str], _body: str, *, missing_prior: bool = False) -> None:
    """Replace only saved status bytes, preserving every other ticket byte."""
    original = ticket_file_path(ticket).read_bytes()
    pattern = rb"(?m)^(prior_status:[ \t]*)(['\"]?)(Resolved)\2([ \t]*\r?)$"
    if missing_prior:
        empty = rb"(?m)^(prior_status:[ \t]*)(?:''|\"\"|[ \t]*)(\r?)$"
        prior_lines = re.findall(rb"(?m)^prior_status:[^\r\n]*", original)
        if prior_lines:
            if len(prior_lines) != 1 or len(re.findall(empty, original)) != 1:
                raise ValidationError("Recovery requires one empty prior_status line")
            payload = re.sub(empty, rb"\1Deployment\2", original, count=1)
        else:
            status = rb"(?m)^(status:[ \t]*Blocked)(\r?\n)"
            if len(re.findall(status, original)) != 1:
                raise ValidationError("Recovery requires one exact status: Blocked line")
            payload = re.sub(status, rb"\1\2prior_status: Deployment\2", original, count=1)
    else:
        if len(re.findall(pattern, original)) != 1:
            raise ValidationError("Recovery requires one exact prior_status: Resolved line")
        payload = re.sub(pattern, rb"\1\2Deployment\2\4", original, count=1)
    temp_dir = get_paths().tracker_root.parent / "tmp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile(dir=temp_dir, delete=False) as handle:
            name = handle.name
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(name, ticket_file_path(ticket))
        name = None
    finally:
        if name is not None and os.path.exists(name):
            os.unlink(name)


def recover_dev_story_099(ticket_id: str, expected: str, target: str, reason: str, author: str,
                          *, missing_prior: bool = False) -> None:
    """Restore the affected story to Deployment after validating its QA state."""
    if (ticket_id, expected, target) != ("DEV-STORY-099", "Resolved", "Deployment"):
        raise ValidationError("Recovery permits only DEV-STORY-099 prior Resolved to Deployment")
    if not reason.strip() or not author.strip():
        raise ValidationError("Recovery requires reason and author")

    with interprocess_lock("recovery"):
        ticket = get_ticket(ticket_id)
        if ticket["type"] != "dev_story" or ticket["status"] != "Blocked":
            raise ValidationError("Recovery requires blocked DEV-STORY-099")
        metadata, body = parse_ticket_file(ticket)
        if missing_prior and metadata.get("prior_status"):
            raise ValidationError("Missing-prior recovery requires absent or empty prior_status")
        if not missing_prior and metadata.get("prior_status") != expected:
            raise ValidationError(f"Recovery expected prior {expected}; stored prior is {metadata.get('prior_status')}")
        history = {}
        if missing_prior:
            required = {
                "20261220-141119-@qa-engineer": ("qa-engineer", "already Resolved"),
                "20261220-141217-@project-manager": ("project-manager", "from QA to Resolved"),
                "20261220-150852-@tech-lead": ("tech-lead", "Prior status: Resolved"),
            }
            for comment_id, (actor, phrase) in required.items():
                comment = get_comment(ticket_id, comment_id)
                if comment["author"] != actor or phrase not in comment["text"]:
                    raise ValidationError(f"Missing-prior recovery lacks historical proof {comment_id}")
                history[comment_id] = dict(comment)
        rows = read_index()
        children = [row for row in rows if row.get("parent") == ticket_id]
        qa = [row for row in children if row["type"] in {"testcase", "testexec", "bug_subtask"}]
        if not _qa_children_eligible(qa, ticket_id, missing_prior=missing_prior):
            raise ValidationError("Recovery requires all QA children Closed")
        if any(row["type"] == "devops" and get_ticket(row["id"])["status"] == "Closed" for row in children):
            raise ValidationError("Recovery denied after completed deployment")
        links = read_link_index()
        links_snapshot = [dict(link) for link in links]
        if not any(
            link.get("link_type") == "Question"
            and link.get("source_ticket") == "QUESTION-256"
            and link.get("target_ticket") == ticket_id
            for link in links
        ):
            raise ValidationError("Recovery requires QUESTION-256 Question link")
        allowed_question_seen = False
        for link in links:
            if link.get("link_type") != "Blocks" or link.get("target_ticket") != ticket_id:
                continue
            source = link.get("source_ticket", "")
            blocker = get_ticket(source)
            if blocker["status"] in {"Closed", "Done", "Canceled", "Rejected", "Duplicated"}:
                continue
            if source != "QUESTION-256" or blocker["type"] != "question" or blocker.get("parent") != ticket_id:
                raise ValidationError(f"Active blocker {source} prevents recovery")
            allowed_question_seen = True
        if not allowed_question_seen:
            raise ValidationError("Recovery requires active QUESTION-256 blocker")

        create_comment(ticket_id, author, "Stage recovery attempt", f"Attempting to change saved prior status {expected if not missing_prior else 'absent'} to {target} while Blocked and QUESTION-256 remain. Reason: {reason.strip()}. Verify result with CLI get before closing the question.")
        fresh = get_ticket(ticket_id)
        fresh_metadata, _ = parse_ticket_file(fresh)
        current_children = [row for row in read_index() if row.get("parent") == ticket_id]
        current_qa = [row for row in current_children if row["type"] in {"testcase", "testexec", "bug_subtask"}]
        if (
            fresh["status"] != "Blocked"
            or (bool(fresh_metadata.get("prior_status")) if missing_prior else fresh_metadata.get("prior_status") != expected)
            or any(get_comment(ticket_id, comment_id) != comment for comment_id, comment in history.items())
            or read_link_index() != links_snapshot
            or sorted((row["id"], row["type"], row.get("parent")) for row in current_children)
            != sorted((row["id"], row["type"], row.get("parent")) for row in children)
            or not _qa_children_eligible(current_qa, ticket_id, missing_prior=missing_prior)
            or any(row["type"] == "devops" and get_ticket(row["id"])["status"] == "Closed" for row in current_children)
            or get_ticket("QUESTION-256")["status"] in {"Closed", "Done", "Canceled", "Rejected", "Duplicated"}
        ):
            raise ValidationError("Recovery state changed after audit attempt; no replacement made")
        metadata["prior_status"] = target
        if missing_prior:
            _write_pending_atomically(ticket, metadata, body, missing_prior=True)
        else:
            _write_pending_atomically(ticket, metadata, body)
        persisted, _ = parse_ticket_file(get_ticket(ticket_id))
        if persisted.get("prior_status") != target:
            raise ValidationError("Recovery write readback did not match Deployment")


_RESOLVED_RECOVERY_HISTORY = {
    "20261228-234835-@python-developer": ("python-developer", "saved prior status absent to Deployment"),
    "20261228-235020-@python-developer": ("python-developer", "status=Deployment"),
    "20261228-235021-@system": ("system", "status=Resolved"),
}
_RESOLVED_RECOVERY_CHILDREN = {
    "DESIGN-088": ("design", "Closed"),
    "DEV-089": ("development", "Closed"),
    "UNITTEST-088": ("unittest", "Closed"),
    "CODEREVIEW-091": ("codereview", "Closed"),
    "TESTCASE-090": ("testcase", "Closed"),
    "TESTEXEC-089": ("testexec", "Closed"),
    "DEVOPS-056": ("devops", "Canceled"),
    "QUESTION-256": ("question", "Resolved"),
    "BUG-SUB-137": ("bug_subtask", "In Progress"),
}
_RESOLVED_RECOVERY_ENGINE = {
    "automations.py": "fbb3cbb359cea8d18aa44d176a49c4e382e7aeed1e28390e82dd4302abd16bec",
    "tickets.py": "7ef6382f8812271df760b8ca3e246e90509d35fc5ee6b75d9571bbabcbb8f9b1",
}


def _verify_resolved_recovery_engine() -> None:
    """Require the two tracker engine modules reviewed at parent merge b3a9adc3."""
    module_dir = Path(__file__).resolve().parent
    for name, expected in _RESOLVED_RECOVERY_ENGINE.items():
        if hashlib.sha256((module_dir / name).read_bytes()).hexdigest() != expected:
            raise ValidationError(f"Resolved recovery requires merged tracker engine: {name}")


def _resolved_recovery_state(ticket_id: str) -> tuple[dict[str, str], list[dict[str, str]], list[dict[str, str]], dict[str, dict[str, str]]]:
    """Read exact live-equivalent story, children, links, and historical proof."""
    ticket = get_ticket(ticket_id)
    metadata, _ = parse_ticket_file(ticket)
    if ticket["type"] != "dev_story" or ticket["status"] != "Resolved" or metadata.get("prior_status"):
        raise ValidationError("Resolved recovery requires DEV-STORY-099 Resolved without prior_status")

    children = [row for row in read_index() if row.get("parent") == ticket_id]
    if {row["id"] for row in children} != set(_RESOLVED_RECOVERY_CHILDREN) or len(children) != len(_RESOLVED_RECOVERY_CHILDREN):
        raise ValidationError("Resolved recovery requires exact DEV-STORY-099 child inventory")
    for row in children:
        kind, status = _RESOLVED_RECOVERY_CHILDREN[row["id"]]
        child = get_ticket(row["id"])
        if (row["type"], row.get("parent"), row["status"], child["type"], child.get("parent"), child["status"]) != (kind, ticket_id, status, kind, ticket_id, status):
            raise ValidationError(f"Resolved recovery requires exact child state: {row['id']}")

    question = get_ticket("QUESTION-256")
    if question["type"] != "question" or question.get("parent") != ticket_id or question["status"] != "Resolved":
        raise ValidationError("Resolved recovery requires QUESTION-256 Resolved")

    links = read_link_index()
    if any(link.get("link_type") == "Blocks" and link.get("target_ticket") == ticket_id for link in links):
        raise ValidationError("Resolved recovery requires no incoming Blocks links")
    questions = [link for link in links if link.get("link_type") == "Question" and link.get("target_ticket") == ticket_id]
    if len(questions) != 1 or questions[0].get("source_ticket") != "QUESTION-256":
        raise ValidationError("Resolved recovery requires exact QUESTION-256 Question link")

    history = {}
    for comment_id, (actor, phrase) in _RESOLVED_RECOVERY_HISTORY.items():
        comment = get_comment(ticket_id, comment_id)
        if comment["author"] != actor or phrase not in comment["text"]:
            raise ValidationError(f"Resolved recovery lacks historical proof {comment_id}")
        history[comment_id] = dict(comment)
    return ticket, children, links, history


def _write_resolved_status_atomically(ticket: dict[str, str], expected_bytes: bytes) -> None:
    """Change exactly one story status line and preserve all other ticket bytes."""
    path = ticket_file_path(ticket)
    original = path.read_bytes()
    if original != expected_bytes:
        raise ValidationError("Resolved recovery ticket bytes changed before replacement")
    parts = original.split(b"---", 2)
    if len(parts) != 3 or parts[0] != b"":
        raise ValidationError("Resolved recovery requires ticket frontmatter")
    frontmatter = parts[1]
    status_lines = re.findall(rb"(?m)^status:[^\r\n]*", frontmatter)
    if len(status_lines) != 1 or status_lines[0] not in {b"status: Resolved", b"status: Resolved\r"}:
        raise ValidationError("Resolved recovery requires one exact status: Resolved line")
    prior_lines = re.findall(rb"(?m)^prior_status:[^\r\n]*", frontmatter)
    if len(prior_lines) > 1 or (prior_lines and prior_lines[0].strip() not in {b"prior_status:", b"prior_status: ''", b'prior_status: ""'}):
        raise ValidationError("Resolved recovery requires absent prior_status")
    changed = re.sub(rb"(?m)^status: Resolved(\r?)$", rb"status: Deployment\1", frontmatter, count=1)
    payload = parts[0] + b"---" + changed + b"---" + parts[2]
    temp_dir = get_paths().tracker_root.parent / "tmp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile(dir=temp_dir, delete=False) as handle:
            name = handle.name
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(name, path)
        name = None
    finally:
        if name is not None and os.path.exists(name):
            os.unlink(name)


def recover_resolved_dev_story_099(ticket_id: str, reason: str, author: str) -> None:
    """Restore one audited stale-engine Resolved story to Deployment."""
    if ticket_id != "DEV-STORY-099" or not reason.strip() or not author.strip():
        raise ValidationError("Resolved recovery permits only DEV-STORY-099 with reason and author")
    _verify_resolved_recovery_engine()
    with interprocess_lock("recovery"):
        ticket, children, links, history = _resolved_recovery_state(ticket_id)
        original_bytes = ticket_file_path(ticket).read_bytes()
        create_comment(ticket_id, author, "Resolved stage recovery attempt", f"Attempting DEV-STORY-099 Resolved to Deployment after the stale-engine transition. Reason: {reason.strip()}. Verify result with CLI get before closing QUESTION-256.")
        fresh, fresh_children, fresh_links, fresh_history = _resolved_recovery_state(ticket_id)
        if (
            fresh != ticket
            or fresh_children != children
            or fresh_links != links
            or fresh_history != history
        ):
            raise ValidationError("Resolved recovery state changed after audit attempt; no replacement made")
        indexed = read_index()
        matching = [row for row in indexed if row["id"] == ticket_id]
        if len(matching) != 1 or matching[0]["status"] != "Resolved":
            raise ValidationError("Resolved recovery requires matching index status")
        changed = [dict(row) for row in indexed]
        next(row for row in changed if row["id"] == ticket_id)["status"] = "Deployment"
        write_index(changed)
        try:
            _write_resolved_status_atomically(ticket, original_bytes)
        except Exception:
            write_index(indexed)
            raise
        if get_ticket(ticket_id)["status"] != "Deployment":
            raise ValidationError("Resolved recovery write readback did not match Deployment")


_CLOSED_QUESTION_CHILDREN = {
    **_RESOLVED_RECOVERY_CHILDREN,
    "QUESTION-256": ("question", "Closed"),
    "BUG-SUB-137": ("bug_subtask", "Closed"),
    "BUG-SUB-139": ("bug_subtask", "In Progress"),
}
_CLOSED_QUESTION_HISTORY = {
    **_RESOLVED_RECOVERY_HISTORY,
    "20270101-211908-@python-developer": ("python-developer", "Resolved to Deployment"),
    "20270101-212200-@system": ("system", "status=Resolved"),
}


def _recovery_commit() -> str:
    """Return the checked-out commit containing the invoked recovery code."""
    module_dir = Path(__file__).resolve().parent
    dirty = subprocess.run(
        ["git", "-C", str(module_dir), "status", "--porcelain", "--untracked-files=no", "--",
         "recovery.py", "cli.py", "argument_parser.py", "../tracker_cli.py"],
        capture_output=True, text=True, timeout=10, check=False,
    )
    if dirty.returncode or dirty.stdout.strip():
        raise ValidationError("Closed-question recovery requires clean committed CLI code")
    result = subprocess.run(
        ["git", "-C", str(module_dir), "rev-parse", "HEAD"],
        capture_output=True, text=True, timeout=10, check=False,
    )
    commit = result.stdout.strip()
    if result.returncode or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValidationError("Closed-question recovery requires a Git commit")
    return commit


def _review_bytes(tech_lead_review_id: str, qa_review_id: str, commit: str) -> dict[str, bytes]:
    """Require two exact BUG139 approvals for the invoked commit."""
    if tech_lead_review_id == qa_review_id:
        raise ValidationError("Closed-question recovery requires distinct review comments")
    result = {}
    for comment_id, actor in ((tech_lead_review_id, "tech-lead"), (qa_review_id, "qa-engineer")):
        if not re.fullmatch(rf"\d{{8}}-\d{{6}}-@{actor}(?:~\d{{3,}})?", comment_id):
            raise ValidationError(f"Closed-question recovery requires valid {actor} review ID")
        path = _comment_file_path("BUG-SUB-139", comment_id)
        original = path.read_bytes()
        comment = get_comment("BUG-SUB-139", comment_id)
        if path.read_bytes() != original:
            raise ValidationError("Closed-question recovery review changed during validation")
        lines = comment["text"].splitlines()
        if (comment["author"] != actor
                or lines.count("Verdict: PASS") != 1
                or lines.count(f"Commit: {commit}") != 1
                or sum(line.startswith("Verdict:") for line in lines) != 1
                or sum(line.startswith("Commit:") for line in lines) != 1):
            raise ValidationError(f"Closed-question recovery requires {actor} review PASS for commit {commit}")
        result[comment_id] = original
    return result


def _closed_question_recovery_state(ticket_id: str) -> tuple[dict[str, str], list[dict[str, str]], list[dict[str, str]], dict[str, dict[str, str]]]:
    """Validate the exact post-Q256 stale-engine incident and its preserved history."""
    ticket = get_ticket(ticket_id)
    metadata, _ = parse_ticket_file(ticket)
    if ticket["type"] != "dev_story" or ticket["status"] != "Resolved" or metadata.get("prior_status"):
        raise ValidationError("Closed-question recovery requires DEV-STORY-099 Resolved without prior_status")

    children = [row for row in read_index() if row.get("parent") == ticket_id]
    if {row["id"] for row in children} != set(_CLOSED_QUESTION_CHILDREN) or len(children) != len(_CLOSED_QUESTION_CHILDREN):
        raise ValidationError("Closed-question recovery requires exact DEV-STORY-099 child inventory")
    for row in children:
        kind, status = _CLOSED_QUESTION_CHILDREN[row["id"]]
        child = get_ticket(row["id"])
        if (row["type"], row.get("parent"), row["status"], child["type"], child.get("parent"), child["status"]) != (kind, ticket_id, status, kind, ticket_id, status):
            raise ValidationError(f"Closed-question recovery requires exact child state: {row['id']}")

    links = read_link_index()
    if any(link.get("link_type") == "Blocks" and link.get("target_ticket") == ticket_id for link in links):
        raise ValidationError("Closed-question recovery requires no incoming Blocks links")
    questions = [link for link in links if link.get("link_type") == "Question" and link.get("target_ticket") == ticket_id]
    if len(questions) != 1 or questions[0].get("source_ticket") != "QUESTION-256":
        raise ValidationError("Closed-question recovery requires exact QUESTION-256 Question link")

    history = {}
    for comment_id, (actor, phrase) in _CLOSED_QUESTION_HISTORY.items():
        comment = get_comment(ticket_id, comment_id)
        if comment["author"] != actor or phrase not in comment["text"]:
            raise ValidationError(f"Closed-question recovery lacks historical proof {comment_id}")
        history[comment_id] = dict(comment)
    return ticket, children, links, history


def recover_closed_question_dev_story_099(ticket_id: str, reason: str, author: str,
                                          tech_lead_review_id: str, qa_review_id: str) -> None:
    """Restore only the second audited false Resolved state to Deployment."""
    if ticket_id != "DEV-STORY-099" or not reason.strip() or not author.strip():
        raise ValidationError("Closed-question recovery permits only DEV-STORY-099 with reason and author")
    _verify_resolved_recovery_engine()
    with interprocess_lock("recovery"):
        commit = _recovery_commit()
        reviews = _review_bytes(tech_lead_review_id, qa_review_id, commit)
        ticket, children, links, history = _closed_question_recovery_state(ticket_id)
        original_bytes = ticket_file_path(ticket).read_bytes()
        create_comment(
            ticket_id, author, "Closed-question stage recovery attempt",
            f"Attempting DEV-STORY-099 Resolved to Deployment after the second stale-engine transition. "
            f"Reason: {reason.strip()}. Verify result with CLI get; no deployment claim.",
        )
        fresh, fresh_children, fresh_links, fresh_history = _closed_question_recovery_state(ticket_id)
        _verify_resolved_recovery_engine()
        if _recovery_commit() != commit or any(
            _comment_file_path("BUG-SUB-139", comment_id).read_bytes() != content
            for comment_id, content in reviews.items()
        ):
            raise ValidationError("Closed-question recovery review changed after audit attempt; no replacement made")
        if (fresh != ticket or fresh_children != children or fresh_links != links
                or fresh_history != history or ticket_file_path(ticket).read_bytes() != original_bytes):
            raise ValidationError("Closed-question recovery state changed after audit attempt; no replacement made")
        indexed = read_index()
        matching = [row for row in indexed if row["id"] == ticket_id]
        if len(matching) != 1 or matching[0]["status"] != "Resolved":
            raise ValidationError("Closed-question recovery requires matching index status")
        changed = [dict(row) for row in indexed]
        next(row for row in changed if row["id"] == ticket_id)["status"] = "Deployment"
        write_index(changed)
        try:
            _write_resolved_status_atomically(ticket, original_bytes)
        except Exception:
            write_index(indexed)
            raise
        if get_ticket(ticket_id)["status"] != "Deployment":
            raise ValidationError("Closed-question recovery write readback did not match Deployment")
