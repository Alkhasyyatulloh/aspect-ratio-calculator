import unittest
from aspect_ratio_calculator import simplify, scale
class T(unittest.TestCase):
    def test_simplify(self): self.assertEqual(simplify(1080,1920),(9,16))
    def test_scale(self): self.assertEqual(scale(1080,1920,new_w=720),(720,1280))
if __name__=="__main__": unittest.main()
