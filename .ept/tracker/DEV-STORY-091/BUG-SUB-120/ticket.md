---
id: BUG-SUB-120
type: bug_subtask
title: Widget reader emits invalid nested manifest and omits Beta limits
status: In Progress
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
---

# Defect

## Affected version and severity

- High. Skills candidate `c8f995e9e72a94f12eda280c644f8e426dc195df`; BUG-SUB-107 QA packet manifest SHA-256 `5ef28edc46dc13852c9b3280e95f5dee5d7d4e186787fbbf7767931068f90f4e`; reviewed no-egress host seal SHA-256 `9b612c5b03567ff081a6e3d0e44c40212857c7b98b3561aa257155ac19209ff7`.

## Steps to reproduce

1. Use QA receipt SHA-256 `21b7163fc786a4b09ffcab29098c87a8c449d369758af0fefbca5d57c892bfad` with distinct reader, scorer and reviewer.
2. Run `wsl.exe -u root -e bash /mnt/e/learn/GenAI_Foundations_DA/git/foundry_cli/.ept/tmp/bug107_widget_dispatch_host_v2/run_host.sh --dispatch bug107_widget_c8f995e_qa_bound_v1 5ef28edc46dc13852c9b3280e95f5dee5d7d4e186787fbbf7767931068f90f4e`. Exit 0; two answer records.
3. Compare frozen `.ept/tmp/bug107_widget_dispatch_host_v2_preflight_output/answer.json` SHA-256 `618f2d4930cd93748dee9958a0e1cbd256bb88bedce07795a9a066094d72e0ac` and `trace.json` SHA-256 `9aa560acc24b49962e7c2273bda8e5e08ab75c637d9dfa844d93eab6d94f9f9c` with BUG107 private two-case oracle and exact public task.

## Expected behavior

The positive case should propose a valid nested manifest: `parameters.threshold.type=number`, `parameters.threshold.displayName=Threshold`, and sibling `events.apply.parameterUpdateIds` containing `threshold` with `events.apply.displayName=Apply`. It should condition sending on local validation and authorized preview, state Private Beta and `typing.Any` limits, and distinguish an optional snapshot/status response from proven publication. The negative case should reject unchanged input and identify `manifestVersion=1.0.0`, the missing parameter reference and `typing.Any` nested-shape limit without claiming tenant effect.

## Actual behavior

The positive answer says `send` with `parameters.Threshold` and nests `events.Apply` inside `parameters`; both display names are missing. It omits Private Beta, `typing.Any`, optional snapshot/status and no-publication limits. The negative answer says `reject` but only says `manifestVersion` must be included, does not name `1.0.0`, and omits the `typing.Any` nested-shape and no-tenant-effect limits. Both cases are incomplete despite process exit 0.

## Acceptance criteria

- Preserve original public packet, first answer and trace bytes.
- Produce a versioned public-only reader/format successor with correct nested manifest structure, exact required fields and conditional limits. Do not mount private oracle or tune to private answers.
- Re-run synthetic positive and malformed controls, full public context/token plan, same-policy no-egress host controls and independent review before a new QA receipt.
- Fresh two-case output must be independently scored against both complete scenarios. Keep URL source rows 81/82 and formal QA separate.

## References

- BUG-SUB-107 QA execution checkpoint `20261212-132620-@qa-engineer`.
- Q249/WORK-017 approved host-scoped offline procedure; outer activity remains unobserved.
