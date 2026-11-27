"""A minimal observe / propose / test / approve / apply / rollback loop.

Only a single managed JSON configuration is mutable. No shell or root access.
"""
import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path
from uuid import uuid4

DEFAULT = {"theme": "dark", "health_interval_seconds": 60}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def validate(value):
    if not isinstance(value, dict) or set(value) != set(DEFAULT):
        raise ValueError("Unexpected configuration fields")
    if value["theme"] not in ("dark", "light"):
        raise ValueError("Unknown theme")
    interval = value["health_interval_seconds"]
    if type(interval) is not int or not 10 <= interval <= 3600:
        raise ValueError("Health interval must be an integer from 10 to 3600")
    return value


class Engine:
    def __init__(self, state):
        self.state = Path(state).expanduser().resolve()
        self.state.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.config = self.state / "settings.json"
        self.journal = self.state / "journal"
        self.journal.mkdir(mode=0o700, exist_ok=True)
        if not self.config.exists():
            self._write(self.config, encode(DEFAULT))

    def _write(self, path, data):
        fd, temp = tempfile.mkstemp(dir=path.parent)
        try:
            with os.fdopen(fd, "wb") as file:
                file.write(data)
                file.flush()
                os.fsync(file.fileno())
            os.replace(temp, path)
        finally:
            if os.path.exists(temp):
                os.unlink(temp)

    def observe(self):
        disk = shutil.disk_usage(self.state)
        report = {"disk_free_bytes": disk.free, "disk_total_bytes": disk.total,
                  "config_sha256": digest(self.config.read_bytes())}
        try:
            report["configuration"] = validate(json.loads(self.config.read_bytes()))
            report["status"] = "healthy"
        except (ValueError, UnicodeError):
            report["status"] = "invalid_configuration"
        return report

    def propose(self, changes=None):
        before = self.config.read_bytes()
        try:
            current = validate(json.loads(before))
            reason = "Requested configuration improvement"
        except (ValueError, UnicodeError):
            current = dict(DEFAULT)
            reason = "Restore valid default configuration"
        if changes is not None:
            if not isinstance(changes, dict):
                raise ValueError("Changes must be an object")
            current = {**current, **changes}
        validate(current)
        plan = {"id": uuid4().hex, "before_sha256": digest(before),
                "after": current, "reason": reason}
        # Validation is deterministic; no arbitrary code is executed.
        return plan

    def apply(self, plan, approval):
        if approval != plan["id"]:
            raise PermissionError("Explicit approval matching plan ID required")
        before = self.config.read_bytes()
        if digest(before) != plan["before_sha256"]:
            raise ValueError("Stale plan; configuration changed")
        after = encode(validate(plan["after"]))
        record = {"before_hex": before.hex(), "after_sha256": digest(after),
                  "plan": plan}
        if not isinstance(approval, str) or len(approval) != 32 or any(c not in '0123456789abcdef' for c in approval):
            raise ValueError("Invalid plan ID")
        entry = self.journal / (approval + ".json")
        if entry.exists():
            raise ValueError("Plan already recorded")
        self._write(entry, encode(record))
        self._write(self.config, after)
        return self.observe()

    def rollback(self, plan_id):
        if not isinstance(plan_id, str) or len(plan_id) != 32 or any(c not in '0123456789abcdef' for c in plan_id):
            raise ValueError("Invalid plan ID")
        record = json.loads((self.journal / (plan_id + ".json")).read_bytes())
        if digest(self.config.read_bytes()) != record["after_sha256"]:
            raise ValueError("Cannot rollback: a subsequent change exists")
        self._write(self.config, bytes.fromhex(record["before_hex"]))
        return self.observe()
