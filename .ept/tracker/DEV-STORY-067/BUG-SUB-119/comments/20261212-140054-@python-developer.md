Subject: Bounded diagnostic record and nonzero incomplete-batch exit
Created: 2026-12-12T14:00:54
Updated: 2026-12-12T14:00:54
---
Local v5 CLI evidence fix .ept/tmp/bug119_structured_adapter_v5/evidence/qualification.json SHA256 3b68f09af500326d52e390921a40c51565fdde1e20ab40d0dbe988af6db59758. Focused CLI subprocess controls verified that malformed/mixed/backend failures write PARTIAL_EVIDENCE and exit 2. Clean, generic, and plan outputs exit 0. Branching process traces retain the first 65536 source bytes as escaped text per stream and a full source SHA, with original byte count if truncated. TL independently passed this scope 20261212-140038-@tech-lead. Exact host remains plan-only; no retry authorized.
