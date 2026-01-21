import unittest
from generator import generate_secure_password as gen

class TestPasswordGenerator(unittest.TestCase):
    
    def test_len(self):
        self.assertEqual(len(gen(8)),8)
        self.assertRaises(ValueError, gen, 7)

    def test_type(self):
        self.assertRaises(TypeError, gen , 'hello')
        self.assertRaises(TypeError, gen , False)
        self.assertRaises(TypeError, gen , 8.2)
        self.assertRaises(TypeError, gen , [8.2, 2112, 2])
        self.assertRaises(TypeError, gen , [8.2])
        self.assertRaises(TypeError, gen , [8])
    
    def test_char_types(self):
        self.assertRaises(ValueError, gen, 8, special_chars=False, numbers=False, lowercase=False, uppercase=False)
        self.assertIsInstance(gen(12, special_chars=True, numbers=False, lowercase=False, uppercase=False), str)
        self.assertIsInstance(gen(12, special_chars=False, numbers=True, lowercase=False, uppercase=False), str)
        self.assertIsInstance(gen(12, special_chars=False, numbers=False, lowercase=True, uppercase=False), str)
        self.assertIsInstance(gen(12, special_chars=False, numbers=False, lowercase=False, uppercase=True), str)