import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OLD_MARK = "ig" + "nius"


class TestDigiBoy(unittest.TestCase):
    def test_python_and_cad_exports(self):
        p = ROOT / "digiboy_pocket_case.py"
        txt = p.read_text(encoding="utf-8")
        ast.parse(txt, filename=str(p))
        self.assertNotIn(OLD_MARK, txt.lower())
        self.assertGreaterEqual(len(list((ROOT / "step").glob("*.step"))), 8)
        self.assertGreaterEqual(len(list((ROOT / "stl").glob("*.stl"))), 8)


if __name__ == "__main__":
    unittest.main()
