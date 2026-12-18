Subject: Widget URL audit locations corrected
Created: 2026-12-16T16:30:25
Updated: 2026-12-16T16:30:25
---
## Correction
Candidate `e6eefa67f180479dd44e54531a7f6342b1c662c1` is a clean successor of `862668b` and changes only four line numbers in `current_url_audit.occurrences`: distribution publish/Marketplace 85/86 to 90/91; integration parameters/OSDK 88/89 to 96/97. Each URL occurs once on its recorded current guide line. Occurrence count, disposition totals, and skill totals remain 202; guide blobs and 4,024-file tree digest remain unchanged.

Earlier 162607 comment incorrectly said URL occurrence list had no Widget guide rows. That applied to historical top-level `url_occurrences`; current list does contain these four rows. Current T24/T25 acceptance stays pending, historical PASS retained. Focused Python tests 18 PASS, Node Widget fixture PASS, CRLF-aware diff check PASS. No private QA fixture, remote publication, or formal T24/J08 credit.
