import unittest
from der_inspector import inspect_tlv, inspect_single

class DERInspectorTests(unittest.TestCase):
    def test_sequence(self):
        x=inspect_single(bytes.fromhex("3003020101"))
        self.assertEqual((x.tag_number,x.length,x.constructed),(16,3,True))
    def test_integer(self):
        x=inspect_single(bytes.fromhex("020101"))
        self.assertEqual((x.tag_class,x.tag_number,x.length),(0,2,1))
    def test_utf8(self):
        self.assertEqual(inspect_single(bytes.fromhex("0c03616263")).length,3)
    def test_long_length(self):
        x=inspect_single(bytes.fromhex("048180")+b"a"*128)
        self.assertEqual(x.length,128)
    def test_indefinite_rejected(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex("30800000"))
    def test_truncated_value(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex("0403aa"))
    def test_nonminimal_long_length(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex("048101aa"))
    def test_trailing_data(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex("02010100"))
    def test_truncated_high_tag(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex("1f81"))
    def test_size_limit(self):
        with self.assertRaises(ValueError): inspect_single(b"\\x04\\x01x", max_size=2)
    def test_bad_type(self):
        with self.assertRaises(TypeError): inspect_tlv("020101")

if __name__ == "__main__": unittest.main()
