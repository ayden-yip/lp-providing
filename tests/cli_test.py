import io
import json
import unittest
from contextlib import redirect_stdout

from pm_lp.cli import main


class CliTest(unittest.TestCase):
    def test_doctor_outputs_safe_mode(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            exit_code = main(["doctor"])

        payload = json.loads(buffer.getvalue())
        self.assertEqual(exit_code, 0)
        self.assertTrue(payload["safe_mode"])
        self.assertEqual(payload["project_name"], "pm_lp")
