"""Narrow audited recovery for the DEV-STORY-099 premature stage transition."""

from __future__ import annotations

import os
import re
import tempfile

from .comments import create_comment, get_comment
from .config import get_paths
from .exceptions import ValidationError
from .index import get_ticket, interprocess_lock, read_index, read_link_index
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
