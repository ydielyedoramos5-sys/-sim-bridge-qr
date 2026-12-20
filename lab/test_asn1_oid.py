import unittest
from asn1_oid import decode_oid_content

class OIDTests(unittest.TestCase):
    def test_common_oid(self):
        self.assertEqual(decode_oid_content(bytes.fromhex('2A864886F70D')), '1.2.840.113549')
    def test_second_arc_over_39(self):
        self.assertEqual(decode_oid_content(bytes.fromhex('8101')), '2.49')
    def test_empty(self):
        with self.assertRaises(ValueError): decode_oid_content(b'')
    def test_truncated(self):
        with self.assertRaises(ValueError): decode_oid_content(bytes.fromhex('2A81'))
    def test_nonminimal(self):
        with self.assertRaises(ValueError): decode_oid_content(bytes.fromhex('2A8001'))
    def test_arc_limit(self):
        with self.assertRaises(ValueError): decode_oid_content(bytes.fromhex('2A010203'), max_arcs=3)
    def test_size_limit(self):
        with self.assertRaises(ValueError): decode_oid_content(b'\x2a\x01', max_octets=1)

if __name__ == '__main__': unittest.main()
