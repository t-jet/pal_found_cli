Subject: Provisional widget guide audit reanchor
Created: 2026-12-05T13:22:12
Updated: 2026-12-05T13:22:12
---
## Developer evidence
- Integrated BUG-SUB-107 provisional guide commit `cff3c64a3e42bad67c8239a324c2dcfde71e7e7e` as `2b67848207eae9092fc9de4ddd9c94d55596fab5` atop reviewed BUG-SUB-106 `88e99ce70fbfe01588d2311f0b4bc5745db1046d`. Guide bytes SHA-256 `f79babd5682665cf520f828fbee8841c550758bd9a87aa82210d588c484694d0`. Audit-only successor `cc1cb73a8125ac57db8964a85a96e6070a085303`, audit SHA-256 `9c1719acb48ac40d30aeeed14c44dc3a48a7fd3f813f18770eb84e75c16c015b`. No push.
- Reanchored two pending DevModeSettingsV2 GitHub URL contexts from lines 43–44 to 78–79. All 221 current raw URL identities match scanned pages; 219 other URL rows unchanged, including 203 prior review objects. Both widget rows remain unreviewed and acceptance blocking. Documented tree digest `ac6ba15569b397f50003c8dc0ac1b95e9ec218ff3577db249a4b5420244ec1f3`; raw scanner digest `fd9316fdbd6e0a647962ea457abba6c9950ca2fa56e5fc03d4a6677813817da0`.
- Five focused tests and `git diff --check` passed. Public URL gate failed as expected at widget line 78. Provisional only: Core069 renderer/contract correction and BUG-SUB-107 independent source/guide review remain before final reanchor or URL clearance.
