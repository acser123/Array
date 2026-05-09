import time
from pynput.keyboard import Key, Controller

class GalagaController:
    def __init__(self):
        self.keyboard = Controller()
        self.key_map = {
            'left': Key.left,
            'right': Key.right,
            'fire': Key.space,
            'insert_coin': '5',
            'start': '1'
        }

    def press_key(self, action, duration=0.05):
        """Press and release a key."""
        key = self.key_map.get(action)
        if key:
            self.keyboard.press(key)
            time.sleep(duration)
            self.keyboard.release(key)

    def hold_key(self, action):
        """Press and hold a key."""
        key = self.key_map.get(action)
        if key:
            self.keyboard.press(key)

    def release_key(self, action):
        """Release a held key."""
        key = self.key_map.get(action)
        if key:
            self.keyboard.release(key)

    def move_left(self, duration=0.05):
        self.press_key('left', duration)

    def move_right(self, duration=0.05):
        self.press_key('right', duration)

    def fire(self):
        self.press_key('fire', 0.02)

    def start_game(self):
        # MAME defaults
        self.press_key('insert_coin')
        time.sleep(0.5)
        self.press_key('start')
