import unittest
from der_inspector import inspect_single, inspect_tree

class DERInspectorTests(unittest.TestCase):
    def test_bad_type(self):
        with self.assertRaises(TypeError): inspect_single('abc')
    def test_indefinite_rejected(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex('30800201010000'))
    def test_integer(self):
        self.assertEqual(inspect_single(bytes.fromhex('020101')).tag_number, 2)
    def test_long_length(self):
        x = bytes.fromhex('048180') + b'x' * 128
        self.assertEqual(inspect_single(x).length, 128)
    def test_nonminimal_long_length(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex('04810178'))
    def test_sequence(self):
        self.assertTrue(inspect_single(bytes.fromhex('3003020101')).constructed)
    def test_size_limit(self):
        with self.assertRaises(ValueError): inspect_single(b'\x02\x01\x01', max_size=2)
    def test_trailing_data(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex('02010100'))
    def test_truncated_high_tag(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex('1f81'))
    def test_truncated_value(self):
        with self.assertRaises(ValueError): inspect_single(bytes.fromhex('0402ff'))
    def test_utf8(self):
        self.assertEqual(inspect_single(bytes.fromhex('0c03616263')).length, 3)
    def test_tree_nested(self):
        tree = inspect_tree(bytes.fromhex('30060201010401ff'))
        self.assertEqual([c['tag_number'] for c in tree['children']], [2,4])
    def test_tree_rejects_bad_child(self):
        with self.assertRaises(ValueError): inspect_tree(bytes.fromhex('30030202ff'))
    def test_tree_depth_limit(self):
        with self.assertRaises(ValueError): inspect_tree(bytes.fromhex('30023000'), max_depth=0)
    def test_tree_node_limit(self):
        with self.assertRaises(ValueError): inspect_tree(bytes.fromhex('3006020101020102'), max_nodes=2)
    def test_tree_opaque_primitive(self):
        tree = inspect_tree(bytes.fromhex('0403ff00aa'))
        self.assertEqual(tree['children'], [])

if __name__ == '__main__': unittest.main()
