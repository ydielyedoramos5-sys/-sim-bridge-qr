import json, tempfile, unittest
from pathlib import Path
from sample_manifest import build_manifest

class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=Path(self.tmp.name)/"fixture.der"
        self.path.write_bytes(bytes.fromhex("3003020101"))
    def tearDown(self): self.tmp.cleanup()
    def build(self, **kw):
        args={"source":"fixture sintético SBL","authorization":"creado localmente para pruebas"}
        args.update(kw); return build_manifest(self.path,**args)
    def test_hash_and_size(self):
        m=self.build(); self.assertEqual(m["size_bytes"],5); self.assertEqual(len(m["sha256"]),64)
    def test_deterministic(self): self.assertEqual(self.build(),self.build())
    def test_json_serializable(self): json.dumps(self.build())
    def test_missing_source(self):
        with self.assertRaises(ValueError): self.build(source=" ")
    def test_missing_authorization(self):
        with self.assertRaises(ValueError): self.build(authorization="")
    def test_unsupported_extension(self):
        p=self.path.with_suffix(".zip"); p.write_bytes(b"x")
        with self.assertRaises(ValueError): build_manifest(p,source="x",authorization="y")
    def test_empty_file(self):
        self.path.write_bytes(b"")
        with self.assertRaises(ValueError): self.build()
    def test_size_limit(self):
        with self.assertRaises(ValueError): self.build(max_size=2)
    def test_marks_no_content_inspection(self):
        m=self.build(); self.assertFalse(m["content_inspected"]); self.assertFalse(m["profile_installed"])

if __name__=="__main__": unittest.main()
