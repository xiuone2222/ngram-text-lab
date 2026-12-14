import struct
import unittest
import generate as generator

class TestGenerator(unittest.TestCase):
    def test_text(self):
        self.assertEqual(generator.sample("tide",42),"tide")
        self.assertEqual(generator.sample(generator.DEFAULT,15),generator.sample(generator.DEFAULT,15))
