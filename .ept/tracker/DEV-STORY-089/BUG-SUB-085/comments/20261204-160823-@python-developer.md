Subject: A06 root cause and fix plan
Created: 2026-12-04T16:08:23
Updated: 2026-12-04T16:08:23
---
## Root cause and plan

- Windows Python 3.11.9 syncio.run() creates a ProactorEventLoop self-pipe via stdlib socket.socketpair. Audit observed socket.__new__, socket.bind(127.0.0.1, 0), and socket.connect(127.0.0.1, ephemeral) before A06 observations. Current guard rejects every socket.* event. Host reports PermissionError as data, so exit 0 does not mean A06 passed.
- Copy reviewed host to a versioned .ept/tmp candidate. Admit only the stdlib Proactor self-pipe socketpair call chain and its exact local bind/connect identity; keep DNS, external socket, HTTP, child and private file controls. Test positive A06 and adverse probes, rehash exact flow, and send bytes to Tech Lead for independent review. Frozen reader, gate and prior QA manifest stay intact.
