Subject: Controlled ZIP timestamp reproduction and fix plan
Created: 2026-12-25T17:22:12
Updated: 2026-12-25T17:22:12
---
## Reproduction
- Exact skills main a1ba9514 in clean isolated .ept/tmp/bug136_zip. Extracted unchanged archive_bytes and patched ZIP localtime to 16:04:00 and 16:04:02 on 2026-12-20. Generated archives differ first at byte 10; both decode identical index.html. Exit 0. Hosted run 50634471160 failed one named-error case after 8,952 passes.
## Root cause and plan
- ZipFile.writestr with string entry name writes current DOS timestamp. Independently loaded example inputs regenerate EXPECTED_BODY, so boundary changes wire bytes. Pin one valid ZIP entry timestamp via ZipInfo while preserving actual upload body, ZIP content and named-error checks. Add controlled boundary regression, run focused REST073 tests, then independent Tech Lead and QA review. No live upload or parent pin edit.
