import unittest
import os
from src.stitch import stitch_clips
from moviepy.editor import ColorClip


class TestConcatService(unittest.TestCase):
    output_file = "tests/final_test.mp4"

    def setUp(self):
        """Create tests directory if needed."""
        os.makedirs("tests", exist_ok=True)

    def tearDown(self):
        """Clean up test files after each test."""
        if os.path.exists(self.output_file):
            os.remove(self.output_file)

    def test_concatenate(self):
        c1 = ColorClip((320, 240), color=(255, 0, 0), duration=1)
        c1 = c1.set_fps(24)
        c2 = ColorClip((320, 240), color=(0, 255, 0), duration=1)
        c2 = c2.set_fps(24)
        stitch_clips([c1, c2], self.output_file)
        self.assertTrue(os.path.exists(self.output_file))
        # Clean up clips
        c1.close()
        c2.close()


if __name__ == "__main__":
    unittest.main()
