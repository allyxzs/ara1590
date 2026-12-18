import os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara1590.core import DEMO, PAGE, analyze, demo_text, grafico_svg
ROOT = os.path.join(os.path.dirname(__file__), "..")
class TestCore(unittest.TestCase):
    def test_demo_score(self):
        s = analyze(DEMO)
        self.assertEqual(s["score"], 59); self.assertEqual(s["done"], 4)
        self.assertEqual(s["flagged"], 3); self.assertEqual(s["overdue"], 0)
        self.assertTrue(s["insights"])
    def test_empty(self):
        s = analyze({"items": []}); self.assertEqual(s["score"], 0); self.assertEqual(s["total"], 0)
    def test_grafico(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as f:
            self.assertEqual(f.read(), grafico_svg())
    def test_demo_text(self):
        self.assertIn("score 59/100", demo_text())
    def _keys(self, lg):
        i = PAGE.index(lg + ": {"); rest = PAGE[i:]
        j = rest.index("}\n") if "}\n" in rest else rest.index("},")
        return set(re.findall(r'"([a-zA-Z]+)":', rest[:j]))
    def test_trilingual(self):
        en = self._keys("en")
        for lg in ("pt", "es"): self.assertEqual(self._keys(lg), en)
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1590-lang"):
            self.assertIn(want, PAGE)
    def test_readmes(self):
        for fn in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, fn), encoding="utf-8") as f: txt = f.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, txt)
if __name__ == "__main__":
    unittest.main()
