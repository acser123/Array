import cv2
import numpy as np
from mss import mss

class GalagaVision:
    def __init__(self, region=None):
        """
        Initialize the vision system.
        region: dict with {'top', 'left', 'width', 'height'} for mss.
        If None, it captures the entire screen.
        """
        self.sct = mss()
        self.region = region
        self.templates = {}

    def set_region(self, region):
        """Set or update the capture region."""
        self.region = region

    def load_template(self, name, path):
        """Load a template image for matching."""
        template = cv2.imread(path, 0)
        if template is None:
            print(f"Warning: Could not load template {path}")
            return False
        self.templates[name] = template
        return True

    def get_screen(self):
        """Capture the screen or a specific region."""
        sct_img = self.sct.grab(self.region if self.region else self.sct.monitors[1])
        img = np.array(sct_img)
        gray = cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)
        return gray

    def find_matches(self, screen, template_name, threshold=0.8):
        """Find all matches of a template in the screen image using NMS."""
        if template_name not in self.templates:
            return []

        template = self.templates[template_name]
        h, w = template.shape

        res = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        loc = np.where(res >= threshold)

        rects = []
        for pt in zip(*loc[::-1]):
            rects.append([int(pt[0]), int(pt[1]), int(w), int(h)])

        # Apply Non-Maximum Suppression to group overlapping rectangles
        rects, weights = cv2.groupRectangles(rects, groupThreshold=1, eps=0.2)

        matches = []
        for (x, y, w, h) in rects:
            matches.append((x + w // 2, y + h // 2))

        return matches

    def find_best_match(self, screen, template_name, threshold=0.8):
        """Find the best match of a template."""
        if template_name not in self.templates:
            return None

        template = self.templates[template_name]
        res = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

        if max_val >= threshold:
            w, h = template.shape[::-1]
            return (max_loc[0] + w // 2, max_loc[1] + h // 2)
        return None
