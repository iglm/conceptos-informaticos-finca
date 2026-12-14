import tempfile, unittest
from pathlib import Path
import notas
class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory(); r = Path(self.d.name)
        (r/"a.md").write_text("---\nid: a1\ntitulo: Alfa\ntipo: decision\netiquetas: cafe, clima\nalias: alfa\n---\n# Alfa\nVer [[b1]] y [[falta]].\n")
        (r/"b.md").write_text("---\nid: b1\ntitulo: Beta\ntipo: leccion\netiquetas: cafe\n---\n# Beta\n")
        (r/"c.md").write_text("# Suelta\n")
        self.notes = notas.collect(r)
    def test_audit(self):
        a = notas.audit(self.notes)
        self.assertEqual(a["rotos"], [("a1","falta")]); self.assertIn("c", a["huerfanas"])
        self.assertEqual(a["backlinks"]["b1"], ["a1"])
    def test_index_and_template(self):
        self.assertIn("a1 | Alfa", notas.index_md(self.notes))
        p = notas.new_note("mision", "Probar cosecha", self.d.name)
        self.assertIn("tipo: mision", p.read_text())
    def test_slug(self): self.assertEqual(notas.slug("Café y Plátano"), "cafe-y-platano")
if __name__ == "__main__": unittest.main()
