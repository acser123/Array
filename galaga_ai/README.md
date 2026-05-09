# Galaga AI Agent for MAME

This project provides a Python-based AI agent that can play Galaga on MAME using visual input (computer vision) and keyboard simulation.

## Features
- **Visual Detection**: Uses OpenCV's template matching to locate the player, enemies, and bullets.
- **Control System**: Uses `pynput` to simulate key presses for movement and firing.
- **Dodge Logic**: Basic logic to avoid incoming enemy bullets.
- **Targeting**: Automatically aligns with enemies to take them down.

## Prerequisites

1.  **Python 3.x**
2.  **MAME** installed and Galaga ROM available.
3.  **Dependencies**:
    ```bash
    pip install opencv-python numpy mss pynput
    ```

## Setup

### 1. Capture Templates
The agent relies on template matching. You need to provide small `.png` images of game elements in a `templates/` directory.
Required templates:
- `player_ship.png`
- `bee.png`
- `butterfly.png`
- `boss.png`
- `enemy_bullet.png`

You can use `capture_templates.py` or any screenshot tool to create these. Make sure they are tightly cropped around the object.

### 2. Configure Region
In `agent.py`, you might want to specify the screen region where MAME is running to improve performance and accuracy:
```python
region = {'top': 100, 'left': 100, 'width': 400, 'height': 600}
agent = GalagaAgent(region=region)
```

## Running the Agent

1.  Launch Galaga in MAME.
2.  Run the agent:
    ```bash
    python galaga_ai/agent.py
    ```
3.  Ensure the MAME window is in focus so it receives the simulated key presses.

## Project Structure
- `vision.py`: Handles screen capture and object detection.
- `controller.py`: Handles keyboard input simulation.
- `agent.py`: Main AI logic loop.
- `capture_templates.py`: Utility for saving game templates.

## Notes
- This agent does not use any Claude or Gemini specific APIs.
- Performance depends on screen resolution and CPU speed.
- Adjust `threshold` values in `agent.py` if detection is too sensitive or not sensitive enough.
