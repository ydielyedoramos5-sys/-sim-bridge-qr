import tempfile, unittest
from pathlib import Path
from persistence import PersistentLab
class PersistenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.path=Path(self.tmp.name)/'lab.db'; self.key=b'x'*32; self.lab=PersistentLab(self.path,self.key)
    def tearDown(self): self.lab.close(); self.tmp.cleanup()
    def test_restart(self):
        self.lab.create('LAB-001'); self.lab.transition('LAB-001','validated'); self.lab.close(); self.lab=PersistentLab(self.path,self.key)
        self.assertEqual(self.lab.read().profiles['LAB-001'][2],'validated')
    def test_duplicate_restart(self):
        self.lab.create('LAB-001'); self.lab.close(); self.lab=PersistentLab(self.path,self.key)
        with self.assertRaises(ValueError): self.lab.create('LAB-001')
    def test_tamper(self):
        self.lab.create('LAB-001'); self.lab.db.execute("UPDATE snapshots SET body='{}'")
        with self.assertRaises(ValueError): self.lab.read()
    def test_wrong_key(self):
        self.lab.create('LAB-001'); other=PersistentLab(self.path,b'y'*32)
        try:
            with self.assertRaises(ValueError): other.read()
        finally: other.close()
    def test_rollback(self):
        self.lab.create('LAB-001'); self.lab.transition('LAB-001','validated')
        with self.assertRaises(ValueError): self.lab.transition('LAB-001','installed')
        self.assertEqual(len(self.lab.read().log),2)
        self.assertEqual(self.lab.db.execute('SELECT count(*) FROM snapshots').fetchone()[0],2)
    def test_middle_deletion(self):
        self.lab.create('LAB-001'); self.lab.transition('LAB-001','validated'); self.lab.transition('LAB-001','installed',True)
        self.lab.db.execute('DELETE FROM snapshots WHERE seq=2')
        with self.assertRaises(ValueError): self.lab.read()
    def test_identity(self):
        with self.assertRaises(ValueError): self.lab.create('123456789')
    def test_tail_deletion_limitation(self):
        self.lab.create('LAB-001'); self.lab.transition('LAB-001','validated'); self.lab.db.execute('DELETE FROM snapshots WHERE seq=2')
        self.assertEqual(self.lab.read().profiles['LAB-001'][2],'created')
