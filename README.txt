# Geometry Dash-Style Crash Test in Pygame

A small Pygame platformer inspired by Geometry Dash where:
- You play as a square that automatically runs and jumps over obstacles.
- If you hit an obstacle, you go to a **revive screen**.
- Reviving costs **4 coins**.
- The revive screen has a red **"CLOSE GAME"** button.
- Clicking that button causes a **real Windows "Not Responding" freeze** by locking the game loop until Windows thinks it has crashed.

---

## 🎮 How to Play
1. Run the game:
   ```bash
   python main.py
controls:
Space to jump
touch obstacle to die
R revive (4 coins)
CLOSE GAME (in revive screen which crashes the game)