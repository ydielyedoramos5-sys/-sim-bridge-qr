import unittest
from standards import get_track, check_pair
class StandardsMatrixTests(unittest.TestCase):
    def test_consumer_v2_pair(self): self.assertTrue(check_pair('SGP.21 v2.7','SGP.22 v2.7')['compatible_pair'])
    def test_consumer_v3_pair(self): self.assertTrue(check_pair('SGP.21 v3.1','SGP.22 v3.1')['compatible_pair'])
    def test_iot_pair(self): self.assertTrue(check_pair('SGP.31 v1.3','SGP.32 v1.3')['compatible_pair'])
    def test_mixed_generations_rejected(self): self.assertFalse(check_pair('SGP.21 v2.7','SGP.22 v3.1')['compatible_pair'])
    def test_unknown_track_rejected(self):
        with self.assertRaises(ValueError): get_track('production')
    def test_asn1_note_recorded(self): self.assertEqual(get_track('consumer-v2')['asn1_note'],'AN-2026-05 v1.0')
    def test_return_is_copy(self):
        x=get_track('consumer-v2'); x['technical']='tampered'
        self.assertEqual(get_track('consumer-v2')['technical'],'SGP.22 v2.7')
    def test_unknown_pair(self): self.assertFalse(check_pair('SGP.21 v9','SGP.22 v9')['compatible_pair'])
if __name__ == '__main__': unittest.main()
