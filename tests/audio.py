import unittest
from src.audio import process_audio
from moviepy.editor import ColorClip, AudioFileClip

class TestAudioService(unittest.TestCase):
    def test_no_audio_clip(self):
        clip = ColorClip((320,240), color=(0,0,0), duration=2)
        processed = process_audio(clip)
        # Clip should remain without audio
        self.assertIsNone(processed.audio)

if __name__ == "__main__":
    unittest.main()
