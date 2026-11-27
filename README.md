# AURORA OS — experimental AI-native Linux project

**Built with AI. Maintained by AI. Evolving with AI.**

An independent open-source initiative exploring a Linux desktop centered on an AI assistant. AURORA OS is a provisional name. The project is not affiliated with, endorsed by, or a product of OpenAI. ChatGPT integration and brand permission are pending; the current code does not connect to ChatGPT or consume subscription/API credits.

## Four pillars
- Self-healing: diagnose failures, propose repairs, and recover safely.
- Self-extending: develop new tools and capabilities as needs arise.
- Self-developing: produce and test applications, system components and drivers where hardware documentation permits.
- Self-improving: measure outcomes and improve software and workflows, not the underlying AI model weights.

## v0.1 proof of concept
A standard-library Python CLI that observes local disk space and its own JSON configuration, proposes validated changes, requires explicit approval, keeps a rollback journal and rejects stale plans. It only modifies its own state directory. It is not yet a Linux distribution, desktop shell, autonomous service, or live AI integration. Run as a regular user in a trusted single-user environment; the journal and plan files are not tamper-proof. No production security claims are made.

Requires Python 3.10+; no dependencies or network access.

```sh
python3 -m unittest discover -s tests -v
python3 -m aurora --state ./demo-state observe
python3 -m aurora --state ./demo-state propose --changes '{"theme":"light"}' --out plan.json
# Inspect plan.json. Copy the displayed plan ID only if you approve the change.
python3 -m aurora --state ./demo-state apply plan.json --approve PLAN_ID
python3 -m aurora --state ./demo-state rollback PLAN_ID
```

The recovery demo: deliberately corrupt the **demo** settings.json, run observe, then generate a new plan with no changes. Apply after reviewing the plan to recover valid defaults. Never run as root or point the demo state at system directories.

See [architecture](docs/architecture.md) and [roadmap](docs/roadmap.md). Apache License 2.0.
