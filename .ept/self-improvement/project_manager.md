## Improvement: Exact candidate preflight

Condition:
- When reader packet reuses frozen skill stage while mutable checkout has moved

Action:
- Do compare staged files with named commit blobs and archive contents, hash task/oracle/manifest/source, confirm oracle outside public root and output absent, then bind verdict to exact packet.
