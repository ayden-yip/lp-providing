import os
import tempfile
import unittest
from unittest import mock

from pm_lp.config import Settings


class SettingsTest(unittest.TestCase):
    def test_defaults_are_safe(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=True):
            settings = Settings.from_env()

        self.assertTrue(settings.dry_run)
        self.assertFalse(settings.enable_trading)
        self.assertFalse(settings.enable_live_orders)
        self.assertTrue(settings.enable_simulation)

    def test_env_overrides_are_applied(self) -> None:
        with mock.patch.dict(
            os.environ,
            {
                "PROJECT_NAME": "custom",
                "ENABLE_TRADING": "true",
                "ENABLE_LIVE_ORDERS": "yes",
            },
            clear=True,
        ):
            settings = Settings.from_env()

        self.assertEqual(settings.project_name, "custom")
        self.assertTrue(settings.enable_trading)
        self.assertTrue(settings.enable_live_orders)

    def test_dotenv_file_is_loaded(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            env_path = os.path.join(temp_dir, ".env")
            with open(env_path, "w", encoding="utf-8") as handle:
                handle.write("PROJECT_NAME=dotenv-project\n")
                handle.write("ENABLE_SIMULATION=false\n")

            with mock.patch.dict(os.environ, {}, clear=True):
                settings = Settings.from_env(env_file=env_path)

        self.assertEqual(settings.project_name, "dotenv-project")
        self.assertFalse(settings.enable_simulation)
