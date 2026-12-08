Subject: 2026-12-04 nested worktree fix and formal candidate blockers
Created: 2026-12-04T20:48:05
Updated: 2026-12-04T20:48:05
---
## 2026-12-04 isolated candidate audit

- Reviewed indexed BA-DES-015 revision 2 and SA-DES-014 REST/verification design, DEV-065 instructions, UNITTEST-064, and the 2026-12-04 Tech Lead scoped review. Existing `ab8ce52aabcef1b0944547323b35c7d4c2c30b15` release verifier already invokes the formal domain adapter. No release verifier change was needed.
- In isolated `.ept/tmp/feature015_dev065_formal_adapter/candidate`, committed `2d3127155a9b8fad1d577899311a3aee71a0c345` on top of `ab8ce52a`. Modified only `tests/test_offline_rest_acceptance.py`. The test now locates the approved workspace `.ept/tmp` when the skills worktree is nested inside it. No QA evidence, ledger, source oracle, formal runner, or distributed skill asset changed. File existence checked by Git and test execution; worktree clean after commit.
- `python -B -m pytest tests/test_feature015_release_gate.py tests/test_offline_rest_acceptance.py -q -k 'not test_published_formal_domain_evidence_matches_candidate and not test_formal_release_guard_rejects_changed_historical_contract'`: 25 passed, 2 deselected, exit 0. The three staged runner tests that failed solely because the nested worktree changed `ROOT.parent` now pass. `ruff check`, `py_compile`, and `git diff --check` each exit 0. Existing requests and pytest-asyncio warnings were not suppressed. Tests use staged SDK/fake transport with network denial.
- Formal adapter on exact commit `2d3127155a9b8fad1d577899311a3aee71a0c345`: exit 1 after eight published reports, 261 operation IDs. A batched Git-blob SHA audit found seven accepted behavior/example pages whose candidate bytes differ from ledger bindings:

| Owner | Accepted page | Ledger SHA-256 | Candidate SHA-256 |
| --- | --- | --- | --- |
| DEV-STORY-087 | `v2/aip_agents/Session.md` | `def28ab09c747be684993d210d5c1d6e0b34a62bc7cbb92e5f307ee723156329` | `f8704825fa5390022e61c05e4b1ce463c626660c89eed29d21d8fe27efd08d56` |
| DEV-STORY-085 | `v2/functions/Execution.md` | `8cc42415c928a72600387a44ddfb0f1a88b29c26745c2417dd6657bd1630f5d8` | `fc240f0e9c85ac75ed55a4d1dbe0373862200bf9909b6b1badfd5701b335cc25` |
| DEV-STORY-085 | `v2/functions/Query.md` | `7465fbf96a845def83e30b6099ce4f609bbe70221afb56eb236ca682b0122f69` | `81f6193977c891fdc41edde9bcf6c3714c0b540bf94a5f1dd7ece2e379c2cf81` |
| DEV-STORY-085 | `v2/functions/ValueType.md` | `d66867f0e0745c6460a84663b54f57dffde7348e9a2c4d6c7d1b1873c2ad6127` | `300827edc834350f236735107c1bf5c1cd464e885187fcb5174bff715689c6d2` |
| DEV-STORY-085 | `v2/functions/VersionId.md` | `73718df5f9ed202ff88ac4f4501f06606e9195600036525d3bf6ae546ebf2571` | `83cdc368df1df970dc5ec1c70b9c1b20648766c1d3e717d8432bdb51c0c2b844` |
| DEV-STORY-087 | `v2/models/ModelStudioConfigVersion.md` | `4622b5cdcd13de36b07db9bb8ac4891d6bb6a87f87d18229b8d5207740097e43` | `5b7e9f318b2341ec529da30abb25056208a1a14e9f5437a099bfb9faf944f3fe` |
| DEV-STORY-079 | `v2/ontologies/ObjectType.md` | `d8d1b6c4f45d457a0258dfd2e1b09c09b614df78386abd3c000de1c18eaf7ef1` | `b124819a9d95eb3fd8198c3bc13cf8ec4f5e36a30eb861d691b03575561b5f54` |

- Release verifier on `ab8ce52a` also exits 1: candidate ledger SHA `60ff700e57bf937f9851aaae81c263f06b4e9985` differs from `ab8ce52a`; input bundle SHA differs; 104 operation asset-row hash failures, 164 QA-pending operations, two model reviews pending, 45 skill reviews pending, and formal adapter failure. The seven asset paths sit under `references/rest/` in the owning skill. The 46 changed historical contract bindings and Q205 isolated reader evidence still need independent QA. Historical report rows and accepted ledger hashes must stay intact until their owners perform scoped semantic review.
- OWASP review of this change: only test path resolution changed; no credentials, endpoint, process permission, or network exception added. No documentation deliverable changed; index update is not applicable. DEV-065 remains In Progress. Full 425-operation immutable candidate acceptance, coverage gate, and full CODEREVIEW-065 remain open.
