# 🚀 Space Shooter Game (Python Turtle)

A fun arcade-style **2D space shooter game** built using Python’s built-in turtle module.  
Control your spaceship, dodge enemies, defeat bosses, and survive as long as possible!

---

## 🎮 Features

- 🚀 Player spaceship with smooth movement
- 🔫 Bullet shooting system
- 👾 Multiple enemy types (different sizes & colors)
- 🧠 Increasing difficulty over time
- 👑 Boss battles with health system
- ⭐ Starfield background for space effect
- ❤️ Lives system with visual color changes
- 📊 Score tracking
- 🔁 Restart & Quit functionality

---

## 🧩 Algorithms Used

This project demonstrates classic computer graphics algorithms:

- **DDA Line Algorithm**  
  Used to draw the player spaceship (triangle)

- **Midpoint Circle Algorithm**  
  Used to render enemies and boss shapes

---

## 🕹️ Controls

| Key        | Action        |
|------------|-------------|
| Up Arrow   | Move Up     |
| Down Arrow | Move Down   |
| Space      | Fire Bullet |
| R          | Restart     |
| Q          | Quit Game   |

---

## 📸 Gameplay Overview

- You control a spaceship on the **left side**
- Enemies spawn from the **right side**
- Shoot enemies to gain points:
  - Small enemy → +5
  - Big enemy → +10
  - Boss → +25
- Boss appears every **150 points**
- Boss requires multiple hits to defeat
- Lose a life if:
  - Enemy passes you
  - You collide with enemy/boss
- Game ends when lives reach **0**

---

## 🛠️ Installation & Setup

### 1. Install Python
Make sure Python 3.x is installed.

### 2. Run the Game

Save your file as `game.py`, then run:

```bash
python game.py