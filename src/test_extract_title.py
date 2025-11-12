import unittest

from src.generate_page import extract_title

class TestBlockFunctions(unittest.TestCase):
    def test_extract_title_basic(self):
        self.assertEqual(extract_title("# Hello"), "Hello")
        

    
if __name__ == "__main__":
    unittest.main()