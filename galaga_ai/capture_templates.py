import cv2
import os
import numpy as np
from mss import mss

def capture_template(name, region):
    """
    Utility to capture a template from the screen.
    region: (left, top, width, height)
    """
    with mss() as sct:
        monitor = {"top": region[1], "left": region[0], "width": region[2], "height": region[3]}
        sct_img = sct.grab(monitor)
        img = np.array(sct_img)
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        if not os.path.exists('templates'):
            os.makedirs('templates')

        filepath = os.path.join('templates', f'{name}.png')
        cv2.imwrite(filepath, img)
        print(f"Saved template {name} to {filepath}")

if __name__ == "__main__":
    print("Galaga Template Capture Utility")
    print("-------------------------------")
    print("This script is intended to be used manually to crop game elements.")
    print("Example: capture_template('player_ship', (100, 500, 32, 32))")

    # In a real scenario, the user would run this and provide coordinates
    # For now, it's a skeleton of how they would populate the templates directory.
