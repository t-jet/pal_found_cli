"""Narrow audited recovery for the DEV-STORY-099 premature stage transition."""

from __future__ import annotations

from .comments import create_comment
from .exceptions import ValidationError
from .index import get_ticket, interprocess_lock, read_index, read_link_index
from .tickets import parse_ticket_file, ticket_file_path, write_ticket_file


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
            raise ValidationError("Recovery expected prior status mismatch")
        rows = read_index()
        children = [row for row in rows if row.get("parent") == ticket_id]
        qa = [row for row in children if row["type"] in {"testcase", "testexec", "bug_subtask"}]
        if not qa or any(get_ticket(row["id"])["status"] != "Closed" for row in qa):
            raise ValidationError("Recovery requires all QA children Closed")
        if any(row["type"] == "devops" and get_ticket(row["id"])["status"] == "Closed" for row in children):
            raise ValidationError("Recovery denied after completed deployment")
        links = read_link_index()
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

        path = ticket_file_path(ticket)
        original_file = path.read_bytes()
        try:
            metadata["prior_status"] = target
            write_ticket_file(ticket, metadata, body)
            create_comment(ticket_id, author, "Pending stage recovery", f"Blocked status and QUESTION-256 preserved; prior status corrected {expected} to {target}. Reason: {reason.strip()}")
        except Exception:
            path.write_bytes(original_file)
            raise
