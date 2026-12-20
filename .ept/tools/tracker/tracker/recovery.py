"""Narrow audited recovery for the DEV-STORY-099 premature stage transition."""

from __future__ import annotations

import os
import tempfile

from .comments import create_comment
from .config import get_paths, get_runtime_config
from .exceptions import ValidationError
from .index import get_ticket, interprocess_lock, read_index, read_link_index
from .tickets import parse_ticket_file, ticket_file_path
from .utils import build_frontmatter_text


def _write_pending_atomically(ticket: dict[str, str], metadata: dict[str, str], body: str) -> None:
    """Replace ticket bytes in one filesystem operation after staging under .ept/tmp."""
    spec = get_runtime_config()["ticket_specs"][ticket["type"]]
    ordered = [field for field in spec["required_fields"] if field != "parent"] + [
        field for field in spec["optional_fields"] if str(metadata.get(field, "")).strip()
    ]
    frontmatter = build_frontmatter_text(metadata, ordered)
    payload = f"---\n{frontmatter}\n---\n\n{body.strip()}\n".encode("utf-8")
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


def recover_dev_story_099(ticket_id: str, expected: str, target: str, reason: str, author: str) -> None:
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
        if metadata.get("prior_status") != expected:
            raise ValidationError(f"Recovery expected prior {expected}; stored prior is {metadata.get('prior_status')}")
        rows = read_index()
        children = [row for row in rows if row.get("parent") == ticket_id]
        qa = [row for row in children if row["type"] in {"testcase", "testexec", "bug_subtask"}]
        if not qa or any(get_ticket(row["id"])["status"] != "Closed" for row in qa):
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

        create_comment(ticket_id, author, "Stage recovery attempt", f"Attempting to change saved prior status {expected} to {target} while Blocked and QUESTION-256 remain. Reason: {reason.strip()}. Verify result with CLI get before closing the question.")
        fresh = get_ticket(ticket_id)
        fresh_metadata, _ = parse_ticket_file(fresh)
        if (
            fresh["status"] != "Blocked"
            or fresh_metadata.get("prior_status") != expected
            or read_link_index() != links_snapshot
            or any(get_ticket(row["id"])["status"] != "Closed" for row in qa)
            or any(row["type"] == "devops" and get_ticket(row["id"])["status"] == "Closed" for row in children)
            or get_ticket("QUESTION-256")["status"] in {"Closed", "Done", "Canceled", "Rejected", "Duplicated"}
        ):
            raise ValidationError("Recovery state changed after audit attempt; no replacement made")
        metadata["prior_status"] = target
        _write_pending_atomically(ticket, metadata, body)
        persisted, _ = parse_ticket_file(get_ticket(ticket_id))
        if persisted.get("prior_status") != target:
            raise ValidationError("Recovery write readback did not match Deployment")
