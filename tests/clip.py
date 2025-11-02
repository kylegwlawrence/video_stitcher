import unittest
import os
from src.clip import process_clip_sections
from moviepy.editor import ColorClip


class TestClipService(unittest.TestCase):
    test_clip_path = "tests/test_clip.mp4"

    def setUp(self):
        """Create test video file."""
        os.makedirs("tests", exist_ok=True)
        self.clip = ColorClip(size=(640, 480), color=(255, 0, 0), duration=5)
        self.clip.write_videofile(self.test_clip_path, fps=24, verbose=False, logger=None)
        self.clip.close()

    def tearDown(self):
        """Clean up test files after each test."""
        if os.path.exists(self.test_clip_path):
            os.remove(self.test_clip_path)

    def test_process_clip_sections(self):
        sections = [[0, 2], [3, 5]]
        clips = process_clip_sections(self.test_clip_path, sections, max_width=320, max_height=240)
        self.assertEqual(len(clips), 2)
        self.assertTrue(all(c.w <= 320 and c.h <= 240 for c in clips))
        # Clean up processed clips
        for c in clips:
            c.close()


if __name__ == "__main__":
    unittest.main()
