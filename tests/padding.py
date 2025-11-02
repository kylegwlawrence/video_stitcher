import unittest
from src.padding import pad_clips
from moviepy.editor import ColorClip

class TestPaddingService(unittest.TestCase):
    def test_pad_clips(self):
        c1 = ColorClip((320,240), color=(0,0,0), duration=2)
        c2 = ColorClip((640,480), color=(255,0,0), duration=2)
        padded = pad_clips([c1,c2])
        # All clips should have same dimensions
        w, h = padded[0].w, padded[0].h
        self.assertTrue(all(c.w == w and c.h == h for c in padded))

if __name__ == "__main__":
    unittest.main()
