import cv2
import numpy as np
import os
from vision import GalagaVision

def test_vision():
    # Create a dummy screen and a dummy template
    screen = np.zeros((100, 100), dtype=np.uint8)
    template = np.ones((10, 10), dtype=np.uint8) * 255

    # Place template in screen
    screen[20:30, 30:40] = 255

    # Save template to a temporary file
    if not os.path.exists('test_templates'):
        os.makedirs('test_templates')
    cv2.imwrite('test_templates/test_obj.png', template)

    vision = GalagaVision()
    vision.load_template('test_obj', 'test_templates/test_obj.png')

    # Test find_best_match
    pos = vision.find_best_match(screen, 'test_obj')
    print(f"Match found at: {pos}")

    # Expected center: (30 + 5, 20 + 5) = (35, 25)
    assert pos == (35, 25)
    print("Vision test passed!")

    # Cleanup
    os.remove('test_templates/test_obj.png')
    os.rmdir('test_templates')

if __name__ == "__main__":
    test_vision()
