import tempfile, unittest, copy
from pathlib import Path
from persistence import PersistentLab
from checkpoint import export_checkpoint, verify_checkpoint
class CheckpointTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.lab=PersistentLab(Path(self.tmp.name)/'lab.db',b'x'*32); self.key=b'y'*32
        self.lab.create('LAB-001'); self.lab.transition('LAB-001','validated'); self.cp=export_checkpoint(self.lab,'LAB-A',self.key)
    def tearDown(self): self.lab.close(); self.tmp.cleanup()
    def verify(self, cp=None, project='LAB-A', key=None): return verify_checkpoint(self.lab,cp if cp is not None else self.cp,project,key or self.key)
    def test_valid(self): self.assertTrue(self.verify())
    def test_tail(self):
        self.lab.db.execute('DELETE FROM snapshots WHERE seq=2')
        with self.assertRaises(ValueError): self.verify()
    def test_empty(self):
        self.lab.db.execute('DELETE FROM snapshots')
        with self.assertRaises(ValueError): self.verify()
    def test_modified_checkpoint(self):
        cp=copy.deepcopy(self.cp); cp['data']['seq']=1
        with self.assertRaises(ValueError): self.verify(cp)
    def test_wrong_key(self):
        with self.assertRaises(ValueError): self.verify(key=b'z'*32)
    def test_wrong_project(self):
        with self.assertRaises(ValueError): self.verify(project='LAB-B')
    def test_new_event_requires_new_checkpoint(self):
        self.lab.transition('LAB-001','installed',True)
        with self.assertRaises(ValueError): self.verify()
        self.assertTrue(self.verify(export_checkpoint(self.lab,'LAB-A',self.key)))
    def test_old_checkpoint_replay_limitation(self):
        self.lab.db.execute('DELETE FROM snapshots WHERE seq=2')
        old=export_checkpoint(self.lab,'LAB-A',self.key)
        self.assertTrue(self.verify(old))
