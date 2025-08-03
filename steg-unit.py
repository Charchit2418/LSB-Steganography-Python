import unittest
import os
from PIL import Image
from steg import encode_message, decode_message  # Assuming your file is named steg_gui.py

class TestSteganographyFunctions(unittest.TestCase):
    def setUp(self):
        # Create a simple blank image to use as input
        self.test_image_path = "test_input.png"
        self.output_image_path = "test_output.png"
        self.secret_message = "This is a hidden message."

        # Create a white RGB image
        image = Image.new("RGB", (100, 100), color=(255, 255, 255))
        image.save(self.test_image_path)

    def tearDown(self):
        # Clean up test files
        if os.path.exists(self.test_image_path):
            os.remove(self.test_image_path)
        if os.path.exists(self.output_image_path):
            os.remove(self.output_image_path)

    def test_encode_and_decode_message(self):
        # Encode the message
        result = encode_message(self.test_image_path, self.secret_message, self.output_image_path)
        self.assertTrue(result)
        self.assertTrue(os.path.exists(self.output_image_path))

        # Decode the message
        decoded_message = decode_message(self.output_image_path)
        self.assertEqual(decoded_message, self.secret_message)

    def test_decode_no_message(self):
        # Decode from an image with no message
        message = decode_message(self.test_image_path)
        self.assertIn("No hidden message", message)

    def test_encode_empty_message(self):
        empty_output_path = "empty_msg_output.png"
        result = encode_message(self.test_image_path, "", empty_output_path)
        self.assertTrue(result)
        decoded = decode_message(empty_output_path)
        self.assertEqual(decoded, "")
        os.remove(empty_output_path)

if __name__ == "__main__":
    unittest.main()
