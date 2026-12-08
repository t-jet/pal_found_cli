Subject: 2026-12-04 v10 developer host preflight; full collect held
Created: 2026-12-04T19:38:46
Updated: 2026-12-04T19:38:46
---
## Versioned host handoff
- Prepared isolated `.ept/tmp/rest089_host_v10_collect` from reviewed v9 host; v9 evidence untouched. V10 gate SHA-256 45c133cd00665ea773bd10fa6e168d6c28350c69eaf8fadc217eb70697caa34c and 18-file flow SHA-256 d43793bd22baf67e330a649adc9a12a79d703a31eadcb1be92f80be3fca20bd6 bind v10 metadata SHA-256 115c40982c77dfcdbf2fc377160ac463616899097c325ce373579fd2488b5d84, public prompt 83ebc743e79e015c61391f145922e83e7859f2a1ff95b3779e982ebe94e47ad2, QA-reviewed public feedback 3e771c030c85ff72d40cc50908080592f620dbe5a35d331680dd7ad45c7ac2ff, 90 submission hashes and exactly 42 changed files against v9.
- Nonexecuting Python -B preflight and validate_gate exit 0: source revision-7 check, 4371 public reader files, 40 operation/9 annex cases, three distinct identities and exact v9 lineage. QA independently verified exact inventory after original reader removed an unlisted `__pycache__`; no listed bytes changed.
- QA found v10 A09 still accepts empty LICENSE and silently filters escaped files. Hold targeted/full collect; original reader preparing v11 A09-only correction. No semantic verdict, formal acceptance or tenant claim.
