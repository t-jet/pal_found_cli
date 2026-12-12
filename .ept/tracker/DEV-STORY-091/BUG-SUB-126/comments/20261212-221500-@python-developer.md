Subject: Developer regression and Resolved DoD evidence
Created: 2026-12-12T22:15:00
Updated: 2026-12-12T22:15:00
---
## Developer verification, 2026-12-12

Root cause: the f1f guide named discovered and authorizations separately while its local fixture showed only discovered.sdks; the nested devSettings.inputSpec.discovered.authorizations path and nonempty local shape were absent. This is a content gap; causal attribution to the historical reader error remains unproven. Fix at immutable skills commit 8268c327b07f90c549602f81adefb06ce3e17ec7 adds the exact path and synthetic read/requiredRead JSON fragment. It reanchors only the two shared Widget current behavior pointers. Independent Architect source and technical review 20261212-214920-@architect passed both operation bindings. QA final fresh reader score 20261212-221151-@qa-engineer and independent Architect score review 20261212-221032-@architect give enable 6/6 and set-manifest 6/6 PASS_SCOPED. QA confirms guide/register continuity through integrated 26489cd6f4ada4e4cdb2c7b8d64684b1bf250112 in comment 20261212-221309-@qa-engineer. Historical f1f set-manifest 4/6 FAIL_SCOPED remains.

## Focused regression

Approved D:/app/Python/python.exe environment has httpx 0.28.1 and pytest 8.3.5. At clean 8268c327 worktree, command D:/app/Python/python.exe -m pytest -q tests/test_offline_rest_091.py -k "DevModeSettingsV2 or manifest_has_meaningful_widget" exited 0: 107 passed, 823 deselected in 0.63s. Existing RequestsDependencyWarning and pytest-asyncio loop-scope deprecation warning appeared; neither was suppressed. Direct command D:/app/Python/python.exe .agents/skills/pal-found-dev/examples/rest/091/v2/widgets/DevModeSettingsV2/invoke_set_widget_set_manifest.py exited 0: serialized request, decoded result, and eight named errors passed under fake transport. Prior miniforge Python collection failure from missing httpx is superseded for this focused regression. No network or tenant mutation occurred.

## DoD and limits

Reviewed indexed SA-DES-014 REST/source and verification guidance, ticket context, and pinned source. Reproduction, expected/actual, environment, root cause, fix and negative stale-pointer control are documented in earlier comments. time_spent_hours=0.5 is reported on this subtask. All five links are registered: parent Contains LINK-02660, outgoing Blocks TESTEXEC-065 LINK-02661, and RelatesTo BUG-SUB-124 LINK-02662, BUG-SUB-125 LINK-02663, DEV-065 LINK-02664. No unresolved QUESTION applies. Developer Resolved DoD is met for this scoped fix. QA owns closure and removal of LINK-02661 during its terminal step. TESTEXEC-065, formal operation and G7 remain HOLD.
