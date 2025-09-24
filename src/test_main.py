import unittest

class TestMainFunctions(unittest.TestCase):
    def test_simple_addition(self):
        """Test that 1 + 1 equals 2."""
        self.assertEqual(1 + 1, 2)

if __name__ == '__main__':
    unittest.main()