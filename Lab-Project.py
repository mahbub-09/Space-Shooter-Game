import turtle
import random
import time

# ---------------- SCREEN ----------------
screen = turtle.Screen()
screen.title("Car Dodging Game - DDA + Circle")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

# ---------------- DDA LINE ----------------
road = turtle.Turtle()
road.hideturtle()
road.penup()

def draw_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for _ in range(steps):
        road.goto(x, y)
        road.dot(3, "white")
        x += x_inc
        y += y_inc

# Draw lanes
draw_line(-100, -300, -100, 300)
draw_line(0, -300, 0, 300)
draw_line(100, -300, 100, 300)

# ---------------- MIDPOINT CIRCLE ----------------
def draw_circle(t, xc, yc, r, color):
    x = 0
    y = r
    p = 1 - r

    def plot(x, y):
        points = [
            ( x,  y), (-x,  y), ( x, -y), (-x, -y),
            ( y,  x), (-y,  x), ( y, -x), (-y, -x)
        ]
        for px, py in points:
            t.penup()
            t.goto(xc + px, yc + py)
            t.dot(4, color)

    plot(x, y)

    while x < y:
        x += 1
        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*(x - y) + 1
        plot(x, y)

# ---------------- PLAYER ----------------
player = turtle.Turtle()
player.hideturtle()
player.penup()

lane_positions = [-150, -50, 50, 150]
current_lane = 1
player.goto(lane_positions[current_lane], -250)

def draw_player():
    player.clear()
    x = lane_positions[current_lane]
    y = -250

    # -------- BODY (using DDA lines) --------
    def draw_line_local(x1, y1, x2, y2):
        dx = x2 - x1
        dy = y2 - y1
        steps = int(max(abs(dx), abs(dy)))
        x_inc = dx / steps
        y_inc = dy / steps
        px, py = x1, y1

        for _ in range(steps):
            player.goto(px, py)
            player.dot(3, "blue")
            px += x_inc
            py += y_inc

    # Rectangle body
    draw_line_local(x-25, y, x+25, y)
    draw_line_local(x+25, y, x+25, y+40)
    draw_line_local(x+25, y+40, x-25, y+40)
    draw_line_local(x-25, y+40, x-25, y)

    # Roof
    draw_line_local(x-15, y+40, x+15, y+40)
    draw_line_local(x+15, y+40, x+10, y+60)
    draw_line_local(x+10, y+60, x-10, y+60)
    draw_line_local(x-10, y+60, x-15, y+40)

    # -------- WHEELS (Midpoint Circle) --------
    draw_circle(player, x-15, y-5, 6, "white")
    draw_circle(player, x+15, y-5, 6, "white")

    # -------- HEADLIGHT --------
    draw_circle(player, x+25, y+20, 3, "yellow")

    # -------- WINDOW LINE --------
    draw_line_local(x-10, y+45, x+10, y+45)

draw_player()

# ---------------- ENEMIES ----------------
enemies = []

def create_enemy():
    enemy = turtle.Turtle()
    enemy.hideturtle()
    enemy.penup()

    enemy.x = random.choice(lane_positions)
    enemy.y = 300
    enemy.color(random.choice(["red", "yellow", "green", "cyan"]))

    enemies.append(enemy)

def draw_enemy(enemy):
    enemy.clear()
    x = enemy.x
    y = enemy.y

    def draw_line_local(x1, y1, x2, y2):
        dx = x2 - x1
        dy = y2 - y1
        steps = int(max(abs(dx), abs(dy)))
        x_inc = dx / steps
        y_inc = dy / steps
        px, py = x1, y1

        for _ in range(steps):
            enemy.goto(px, py)
            enemy.dot(3, enemy.pencolor())
            px += x_inc
            py += y_inc

    # Body
    draw_line_local(x-25, y, x+25, y)
    draw_line_local(x+25, y, x+25, y+40)
    draw_line_local(x+25, y+40, x-25, y+40)
    draw_line_local(x-25, y+40, x-25, y)

    # Roof
    draw_line_local(x-15, y+40, x+15, y+40)
    draw_line_local(x+15, y+40, x+10, y+60)
    draw_line_local(x+10, y+60, x-10, y+60)
    draw_line_local(x-10, y+60, x-15, y+40)

    # Wheels
    draw_circle(enemy, x-15, y-5, 6, "white")
    draw_circle(enemy, x+15, y-5, 6, "white")

# ---------------- CONTROLS ----------------
def update_player():
    player.goto(lane_positions[current_lane], -250)
    draw_player()

def move_left():
    global current_lane
    if current_lane > 0:
        current_lane -= 1
        update_player()

def move_right():
    global current_lane
    if current_lane < len(lane_positions) - 1:
        current_lane += 1
        update_player()

screen.listen()
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")

# ---------------- SCORE DISPLAY ----------------
score = 0
enemy_speed = 5

score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.color("white")
score_writer.goto(-280, 260)

speed_writer = turtle.Turtle()
speed_writer.hideturtle()
speed_writer.penup()
speed_writer.color("cyan")
speed_writer.goto(150, 260)

def update_display():
    score_writer.clear()
    score_writer.write(f"Score: {score}", font=("Arial", 14, "bold"))

    speed_writer.clear()
    speed_writer.write(f"Speed: {enemy_speed:.1f}", font=("Arial", 14, "bold"))

update_display()

# ---------------- GAME LOOP ----------------
spawn_timer = 0
game_running = True

while game_running:
    screen.update()
    time.sleep(0.02)

    spawn_timer += 1

    if spawn_timer > 30:
        create_enemy()
        spawn_timer = 0

    for enemy in enemies[:]:
        enemy.y -= enemy_speed
        draw_enemy(enemy)

        # Collision
        if abs(enemy.x - lane_positions[current_lane]) < 20 and abs(enemy.y + 250) < 40:
            game_running = False

        # Remove off-screen
        if enemy.y < -300:
            enemy.clear()
            enemies.remove(enemy)
            score += 1

            # 🔥 Speed increases every 10 points
            if score % 10 == 0:
                enemy_speed += 1

            update_display()

# ---------------- GAME OVER ----------------
over = turtle.Turtle()
over.hideturtle()
over.color("red")
over.write("GAME OVER", align="center", font=("Arial", 24, "bold"))

final = turtle.Turtle()
final.hideturtle()
final.penup()
final.goto(0, -40)
final.color("white")
final.write(f"Final Score: {score}", align="center", font=("Arial", 18, "bold"))

turtle.done()