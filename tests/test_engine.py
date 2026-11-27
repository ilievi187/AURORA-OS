import tempfile
import unittest
from aurora.engine import Engine, DEFAULT


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.engine = Engine(self.tmp.name)

    def test_observe(self):
        self.assertEqual(self.engine.observe()['status'], 'healthy')

    def test_propose_does_not_modify(self):
        original = self.engine.config.read_bytes()
        self.engine.propose({'theme': 'light'})
        self.assertEqual(self.engine.config.read_bytes(), original)

    def test_approval_required(self):
        plan = self.engine.propose({'theme': 'light'})
        with self.assertRaises(PermissionError):
            self.engine.apply(plan, 'wrong')

    def test_apply_and_rollback(self):
        plan = self.engine.propose({'theme': 'light'})
        self.assertEqual(self.engine.apply(plan, plan['id'])['configuration']['theme'], 'light')
        self.assertEqual(self.engine.rollback(plan['id'])['configuration'], DEFAULT)

    def test_invalid_config_recovery(self):
        self.engine.config.write_text('not JSON')
        self.assertEqual(self.engine.observe()['status'], 'invalid_configuration')
        plan = self.engine.propose()
        self.assertEqual(self.engine.apply(plan, plan['id'])['status'], 'healthy')

    def test_unknown_fields(self):
        with self.assertRaises(ValueError):
            self.engine.propose({'arbitrary_command': 'whoami'})

    def test_stale_plan(self):
        old = self.engine.propose({'theme': 'light'})
        new = self.engine.propose({'health_interval_seconds': 120})
        self.engine.apply(new, new['id'])
        with self.assertRaises(ValueError):
            self.engine.apply(old, old['id'])

    def test_invalid_interval(self):
        with self.assertRaises(ValueError):
            self.engine.propose({'health_interval_seconds': True})

    def test_rollback_conflict(self):
        first = self.engine.propose({'theme': 'light'})
        self.engine.apply(first, first['id'])
        next_plan = self.engine.propose({'health_interval_seconds': 120})
        self.engine.apply(next_plan, next_plan['id'])
        with self.assertRaises(ValueError):
            self.engine.rollback(first['id'])

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            self.engine.rollback('../outside')


if __name__ == '__main__':
    unittest.main()
