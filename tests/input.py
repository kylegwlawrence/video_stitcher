import unittest
import os
import shutil
from src import input as input_vid


class TestInputService(unittest.TestCase):
    test_folder = "tests/test_videos"

    def tearDown(self):
        """Clean up test files after each test."""
        if os.path.exists(self.test_folder):
            shutil.rmtree(self.test_folder)

    def test_generate_csv(self):
        os.makedirs(self.test_folder, exist_ok=True)
        # Create dummy files
        filenames = ["a.mp4", "b.mov"]
        for f in filenames:
            with open(os.path.join(self.test_folder, f), "w") as _:
                pass
        output_file = os.path.join(self.test_folder, "clips.csv")
        input_vid.generate_input_file(self.test_folder, output_file, "csv")
        self.assertTrue(os.path.exists(output_file))

    def test_load_clip_data_csv(self):
        # Setup for this test
        os.makedirs(self.test_folder, exist_ok=True)
        filenames = ["a.mp4", "b.mov"]
        for f in filenames:
            with open(os.path.join(self.test_folder, f), "w") as _:
                pass
        output_file = os.path.join(self.test_folder, "clips.csv")
        input_vid.generate_input_file(self.test_folder, output_file, "csv")

        # Now test loading
        data = input_vid.load_clip_data(output_file)
        self.assertEqual(len(data), 2)


if __name__ == "__main__":
    unittest.main()
