import time
import os
from vision import GalagaVision
from controller import GalagaController

class GalagaAgent:
    def __init__(self, region=None):
        self.vision = GalagaVision(region)
        self.controller = GalagaController()
        self.templates_dir = 'templates'

        # Load templates if they exist
        if os.path.exists(self.templates_dir):
            for filename in os.listdir(self.templates_dir):
                if filename.endswith('.png'):
                    name = os.path.splitext(filename)[0]
                    self.vision.load_template(name, os.path.join(self.templates_dir, filename))

    def run(self):
        print("Starting Galaga AI Agent... Press Ctrl+C to stop.")
        try:
            while True:
                screen = self.vision.get_screen()

                # 1. Find player ship
                player_pos = self.vision.find_best_match(screen, 'player_ship')

                # 2. Find enemies
                # We can look for different types of enemies
                enemies = []
                for enemy_type in ['bee', 'butterfly', 'boss']:
                    enemies.extend(self.vision.find_matches(screen, enemy_type))

                # 3. Find enemy bullets (to dodge)
                bullets = self.vision.find_matches(screen, 'enemy_bullet', threshold=0.7)

                if player_pos:
                    px, py = player_pos

                    # Basic AI Logic:
                    # - Dodge bullets if they are close
                    # - Align with the closest enemy and fire

                    target_x = px

                    # Simple dodging
                    danger = False
                    for bx, by in bullets:
                        if abs(bx - px) < 20 and by < py:
                            danger = True
                            if bx < px:
                                target_x = px + 30
                            else:
                                target_x = px - 30
                            break

                    if not danger and enemies:
                        # Find closest enemy in terms of X distance or just any enemy
                        # To keep it simple, we target the first enemy in the list
                        ex, ey = enemies[0]
                        target_x = ex

                    # Movement
                    if target_x < px - 5:
                        self.controller.move_left()
                    elif target_x > px + 5:
                        self.controller.move_right()

                    # Firing: Always fire if there are enemies
                    if enemies:
                        self.controller.fire()

                # Small delay to control loop speed
                time.sleep(0.01)

        except KeyboardInterrupt:
            print("Stopping Galaga AI Agent.")

if __name__ == "__main__":
    # Example usage:
    # Set the region to your MAME window for better performance
    # region = {'top': 100, 'left': 100, 'width': 400, 'height': 600}
    agent = GalagaAgent()
    agent.run()
