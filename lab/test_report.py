import unittest, tempfile, json, copy
from pathlib import Path
from persistence import PersistentLab
from checkpoint import export_checkpoint
from report import export_report, verify_report
class ReportTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.lab=PersistentLab(Path(self.tmp.name)/'lab.db',b'x'*32); self.key=b'y'*32
        self.lab.create('LAB-PRIVATE-001'); self.lab.transition('LAB-PRIVATE-001','validated')
        self.cp=export_checkpoint(self.lab,'LAB-A',self.key)
    def tearDown(self): self.lab.close(); self.tmp.cleanup()
    def report(self): return export_report(self.lab,self.cp,'LAB-A',self.key)
    def test_counts(self):
        d=self.report()['data']; self.assertEqual((d['profiles'],d['events'],d['states']),(1,2,{'validated':1}))
    def test_redaction(self): self.assertNotIn('LAB-PRIVATE-001',json.dumps(self.report()))
    def test_roundtrip(self): self.assertTrue(verify_report(json.loads(json.dumps(self.report())),'LAB-A',self.key))
    def test_tamper(self):
        r=self.report(); r['data']['profiles']=99; self.assertFalse(verify_report(r,'LAB-A',self.key))
    def test_wrong_key(self): self.assertFalse(verify_report(self.report(),'LAB-A',b'z'*32))
    def test_wrong_project(self): self.assertFalse(verify_report(self.report(),'LAB-B',self.key))
    def test_stale_checkpoint(self):
        self.lab.create('LAB-002')
        with self.assertRaises(ValueError): self.report()
    def test_malformed(self): self.assertFalse(verify_report({},'LAB-A',self.key))
