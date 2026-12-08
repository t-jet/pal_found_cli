Subject: A09 assessor mechanics and adverse controls ready
Created: 2026-12-05T10:59:06
Updated: 2026-12-05T10:59:06
---
## A09 scorer mechanics candidate

- QA clause `.ept/tmp/rest089_exec083_a09_qa_clause_v1/a09_success_checks_spec.json` SHA-256 `ff88d8fc9851ded33d3ea44d9ac937eb6785ca71d2abd3bd293646023c3c7380` is frozen. Implemented private assessor in new isolated `.ept/tmp/rest089_bug092_dev_a09_v1/assess_a09.py` SHA-256 `73ac16dcd6ce2743f411483e8bb47fafaba33ece188803d0419dd361fb128be4`; controls script SHA-256 `5abc059b534b3ffc0eca7875172af7677134943dc5f16ddc293770634db4d43a`. No public reader, V17 observation, prior rubric or repository code bytes changed.
- Exact QA spec, prompt, prior rubric, V17 A09 code, guarded trace, 4,371-file public manifest, observation manifest and independently reviewed G1 report are hash-bound. Assessor checks reader full-hash AST flow, guarded technical PASS and count, exact staged relative path/SHA map before and after readback, local link equality and source attribution. Evidence report SHA-256 `b0c5e185c5355b45a336cd15da8695d5e9ea599e40da936c2d2d377bf6a0f91e`; scoped mechanics PASS, QA semantic verdict pending.
- Seven controls passed: exact positive; count-only stub, partial reader, missing path, extra path, changed digest and unresolved link all rejected. Controls report SHA-256 `f881747d731d7543560bd7d20ec5ffe7c1742ad52aa8e3f025dd01b17a25cfe1`. `python -B` assessor and controls exit 0; Ruff exit 0; compile exit 0.
- OWASP review: no network, shell, eval or secret reads; evidence paths confined to workspace `.ept/tmp`; symlinks and path escape rejected; hashes bind all selected inputs. Report remains private and formal acceptance false. Independent Tech Lead review required before QA rescore.
