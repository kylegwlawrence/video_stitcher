import unittest
from utils.helpers import parse_sections

class TestHelpers(unittest.TestCase):
    def test_parse_sections(self):
        # Multiple sections
        self.assertEqual(parse_sections("0-2,3.5-5"), [[0.0,2.0],[3.5,5.0]])
        # Only start
        self.assertEqual(parse_sections("1-"), [[1.0,None]])
        # Only end
        self.assertEqual(parse_sections("-2.5"), [[None,2.5]])
        # Empty string → full clip
        self.assertEqual(parse_sections(""), [])
        # Mixed
        self.assertEqual(parse_sections("0-1,-3,4-"), [[0.0,1.0],[None,3.0],[4.0,None]])

if __name__ == "__main__":
    unittest.main()
