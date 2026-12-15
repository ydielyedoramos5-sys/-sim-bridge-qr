import unittest
from studio import Lab
class Tests(unittest.TestCase):
    def setUp(self): self.l=Lab(); self.i='LAB-001'; self.l.create(self.i)
    def test_create(self): self.assertEqual(self.l.profiles[self.i][2],'created')
    def test_validate(self): self.l.transition(self.i,'validated'); self.assertEqual(self.l.profiles[self.i][2],'validated')
    def test_tamper(self):
        self.l.profiles[self.i][0]+='x'
        with self.assertRaises(ValueError): self.l.transition(self.i,'validated')
    def test_duplicate(self):
        with self.assertRaises(ValueError): self.l.create(self.i)
    def test_early_activation(self):
        with self.assertRaises(ValueError): self.l.transition(self.i,'active')
    def test_install(self):
        self.l.transition(self.i,'validated')
        with self.assertRaises(ValueError): self.l.transition(self.i,'installed')
        self.l.transition(self.i,'installed',True); self.assertEqual(self.l.profiles[self.i][2],'installed')
    def test_disable(self):
        self.l.transition(self.i,'validated'); self.l.transition(self.i,'installed',True); self.l.transition(self.i,'active'); self.l.transition(self.i,'disabled'); self.assertEqual(self.l.profiles[self.i][2],'disabled')
    def test_log(self): self.l.transition(self.i,'validated'); self.assertEqual(self.l.log,[(self.i,'created'),(self.i,'validated')])
if __name__=='__main__': unittest.main()
