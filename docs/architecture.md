# Proposed architecture

1. Linux foundation: Arch-based prototype in a VM, existing kernel and drivers, standard desktop and recovery boot. Distribution selection is provisional.
2. AI desktop shell: chat-first UI with normal application launcher, files, terminal and offline recovery interface.
3. Model adapter: supported ChatGPT integration only after verifying eligibility, authentication, permissions and cost. No cookie scraping or subscription bypass. Optional offline adapter; no network calls by default.
4. Evolution Engine: observe → propose → evaluate → approve → deploy → verify → rollback. Model output is untrusted data; typed proposals cross a policy boundary.
5. Tool and skill registry inspired by Hermes: versioned manifests, scoped capabilities, test evidence, provenance and optional MCP access.
6. Execution boundary: unprivileged worker; sandboxed build/test environments; privileged changes require separately authorized broker; protected policy, approval and recovery components cannot be rewritten by the model.
7. State and learning: local audit history, outcome metrics, skill revisions and user-controlled memory; sensitive information excluded from model requests unless explicitly allowed.
8. Release engineering: signed artifacts, reproducible builds where feasible, snapshot and rollback, hardware-in-loop tests for drivers.

## v0.1 trust boundary
The current CLI supports one managed settings JSON file, deterministic schema validation and a journal. It does not implement an OS sandbox, concurrent writers, cryptographic approval signatures, crash recovery, privileged tasks, automatic evaluation, MCP server or real model calls. User-supplied paths are intended for trusted local demo use only. The plan ID is a confirmation affordance, not a security credential. Before accepting AI-generated plans, bind approval to the reviewed plan digest and implement a protected broker and strict path isolation.
