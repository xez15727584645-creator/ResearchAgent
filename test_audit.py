import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from audit import audit


class AuditTests(unittest.TestCase):
    def test_missing_identifier(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "runs.csv"
            for model, seed, missing in [("a", "", "seed"), ("  ", "1", "model")]:
                with self.subTest(missing=missing):
                    path.write_text(
                        f"model,seed,split,fde\n{model},{seed},val,1\n{model},{seed},test,2\n",
                        encoding="utf-8",
                    )
                    with self.assertRaisesRegex(ValueError, f"missing {missing}"):
                        audit(path)
