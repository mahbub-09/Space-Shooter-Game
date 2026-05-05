import turtle
import random
import time

# Screen
screen = turtle.Screen()
screen.title("Space-Shooter Game")
screen.bgcolor("#001a00")  # Deep space dark color
screen.setup(800, 600)
screen.tracer(0)

# Create starfield
stars = turtle.Turtle()
stars.hideturtle()
stars.speed(0)
stars.color("white")
stars.penup()

for _ in range(100):
    x = random.randint(-400, 400)
    y = random.randint(-300, 300)
    stars.goto(x, y)
    stars.dot(random.randint(1, 3))

# Game state
score = 0
lives = 3
game_over = False
boss = None
next_boss_score = 100
boss_hits_required = 10

# UI
ui = turtle.Turtle()
ui.hideturtle()
ui.color("white")
ui.penup()

def draw_ui():
    ui.clear()
    ui.goto(-380, 260)
    ui.write(f"Score: {score}   Lives: {lives}", font=("Arial", 14, "normal"))

# ---------------------------
# DDA LINE (PLAYER)
# ---------------------------
def dda_line(t, x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    if steps == 0:
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1

    t.penup()
    t.goto(round(x), round(y))
    t.pendown()

    for _ in range(steps):
        x += x_inc
        y += y_inc
        t.goto(round(x), round(y))

# ---------------------------
# MIDPOINT CIRCLE (ENEMY)
# ---------------------------
def midpoint_circle(t, xc, yc, r):
    x = 0
    y = r
    p = 1 - r

    def plot(x, y):
        pts = [
            (xc+x, yc+y),(xc-x, yc+y),(xc+x, yc-y),(xc-x, yc-y),
            (xc+y, yc+x),(xc-y, yc+x),(xc+y, yc-x),(xc-y, yc-x)
        ]
        for px, py in pts:
            t.penup()
            t.goto(px, py)
            t.pendown()
            t.dot(2)

    plot(x, y)

    while x < y:
        x += 1
        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*x - 2*y + 1
        plot(x, y)

# ---------------------------
# PLAYER
# ---------------------------
player = turtle.Turtle()
player.hideturtle()
player.color("blue")
player.penup()
player.goto(-350, 0)

def update_player_color():
    """Update player color based on lives remaining"""
    if lives == 3:
        player.color("blue")
    elif lives == 2:
        player.color("orange")
    elif lives == 1:
        player.color("red")

def lose_life():
    global lives, game_over
    lives -= 1
    update_player_color()
    draw_player()
    draw_ui()

    if lives <= 0:
        game_over = True
        show_game_over()

def draw_player():
    player.clear()
    x, y = player.xcor(), player.ycor()

    p1 = (x, y)
    p2 = (x - 20, y + 10)
    p3 = (x - 20, y - 10)

    player.penup()

    # Use DDA to draw triangle edges
    dda_line(player, p1[0], p1[1], p2[0], p2[1])
    dda_line(player, p2[0], p2[1], p3[0], p3[1])
    dda_line(player, p3[0], p3[1], p1[0], p1[1])

player_speed = 20

# ---------------------------
# BOSS
# ---------------------------
def calculate_boss_hits(score_threshold):
    """Calculate hits required based on score"""
    boss_level = (score_threshold // 150)
    hits = min(10 + (boss_level - 1) * 3, 25)  # 10, 13, 16, 19, 22, 25
    return hits

def create_boss():
    global boss_hits_required
    b = turtle.Turtle()
    b.hideturtle()
    b.penup()
    b.color("white")
    b.goto(350, 0)
    b.is_boss = True
    b.size_factor = 3.0  # Huge enemy
    b.health = boss_hits_required
    b.enemy_color = "white"
    return b

def draw_boss(b):
    b.clear()
    x0, y0 = int(b.xcor()), int(b.ycor())
    r = int(10 * b.size_factor)

    b.color("white")
    
    x = 0
    y = r
    p = 1 - r

    def draw_scanline(cx, cy, x, y):
        # horizontal fill using your DDA
        dda_line(b, cx - x, cy + y, cx + x, cy + y)
        dda_line(b, cx - x, cy - y, cx + x, cy - y)
        dda_line(b, cx - y, cy + x, cx + y, cy + x)
        dda_line(b, cx - y, cy - x, cx + y, cy - x)


    while x <= y:
        draw_scanline(x0, y0, x, y)

        x += 1
        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*x - 2*y + 1

    # --- keep your HP text exactly the same ---
    b.penup()
    b.goto(x0, y0 - r - 15)
    b.write(f"Boss HP: {b.health}", align="center", font=("Arial", 12, "normal"))

    b.goto(x0, y0)

# ---------------------------
# BULLET
# ---------------------------
bullets = []
bullet_speed = 15

def create_bullet():
    b = turtle.Turtle()
    b.shape("square")
    b.color("yellow")
    b.shapesize(0.2, 0.6)
    b.penup()
    b.goto(player.xcor()+10, player.ycor())
    b.setheading(0)
    return b

# ---------------------------
# ENEMIES
# ---------------------------
enemies = []
lanes = [-280, -240, -200, -160, -120, -80, -40, 0, 40, 80, 120, 160, 200, 240, 280]
enemy_colors = ["magenta", "orange", "lime", "gold", "pink", "cyan"]

def get_safe_position(allowed_lanes=None):
    x = random.randint(250, 350)
    lane_pool = allowed_lanes if allowed_lanes else lanes
    y = random.choice(lane_pool)
    return x, y

def draw_enemy(e):
    e.clear()
    x, y = e.xcor(), e.ycor()
    r = int(10 * e.size_factor)
    e.penup()
    e.goto(x, y)
    e.pendown()
    e.color(e.enemy_color)
    e.dot(r * 2)  # Filled circle

def reset_enemy(e):
    e.clear()

    # Only 2 sizes: small (0.7) or big (1.5)
    size = 0.7 if random.random() < 0.5 else 1.5
    e.size_factor = size
    e.enemy_color = random.choice(enemy_colors)

    if size == 0.7:
        allowed_lanes = [lane for lane in lanes if -200 <= lane <= 200]
    else:
        allowed_lanes = lanes

    x, y = get_safe_position(allowed_lanes)
    e.goto(x, y)
    draw_enemy(e)

def create_enemy():
    e = turtle.Turtle()
    e.hideturtle()
    e.penup()
    e.enemy_color = random.choice(enemy_colors)
    reset_enemy(e)
    return e

# fewer enemies (performance)
for _ in range(3):
    enemies.append(create_enemy())

enemy_speed = 2

# ---------------------------
# CONTROLS
# ---------------------------
def move_up():
    if not game_over:
        player.sety(min(player.ycor()+player_speed, 260))
        draw_player()

def move_down():
    if not game_over:
        player.sety(max(player.ycor()-player_speed, -260))
        draw_player()

def fire():
    if not game_over:
        bullets.append(create_bullet())

screen.listen()
screen.onkeypress(move_up, "Up")
screen.onkeypress(move_down, "Down")
screen.onkeypress(fire, "space")

# ---------------------------
# COLLISION
# ---------------------------
def is_collision(t1, t2):   # t1 = bullet/player, t2 = enemy/boss
    size = getattr(t2, "size_factor", 1)
    return t1.distance(t2) < (15 * size)

# ---------------------------
# GAME OVER
# ---------------------------
def show_game_over():
    ui.goto(0, 0)
    ui.write("GAME OVER\nR = Restart | Q = Quit",
             align="center", font=("Arial", 18, "bold"))

def restart():
    global score, lives, game_over, boss, next_boss_score, boss_hits_required
    score = 0
    lives = 3
    game_over = False
    next_boss_score = 150
    boss_hits_required = 10
    
    for b in bullets:
        b.hideturtle()
    bullets.clear()
    
    if boss:
        boss.clear()
        boss = None

    player.goto(-350, 0)
    update_player_color()
    draw_player()

    for e in enemies:
        reset_enemy(e)

    draw_ui()

def quit_game():
    turtle.bye()

screen.onkeypress(restart, "r")
screen.onkeypress(quit_game, "q")

# Init
draw_player()
draw_ui()

# ---------------------------
# MAIN LOOP
# ---------------------------
while True:
    time.sleep(0.02)  # ~50 FPS for smooth but controlled movement
    screen.update()

    if game_over:
        continue

    # Bullets
    for bullet in bullets[:]:
        bullet.forward(bullet_speed)
        if bullet.xcor() > 400:
            bullet.hideturtle()
            bullets.remove(bullet)

    # Boss handling
    if score >= next_boss_score and boss is None:
        boss_hits_required = calculate_boss_hits(next_boss_score)
        boss = create_boss()
        next_boss_score += 150
    
    if boss:
        # Boss movement
        boss.setx(boss.xcor() - enemy_speed * 0.5)  # Boss moves slower
        
        if boss.xcor() < -400:
            boss.clear()
            boss = None
            lose_life()
        else:
            draw_boss(boss)
        
        # Bullet hit boss
        if boss:
            for bullet in bullets[:]:
                if is_collision(bullet, boss):
                    bullet.hideturtle()
                    bullets.remove(bullet)
                    
                    boss.health -= 1
                    if boss.health <= 0:
                        score += 25
                        boss.clear()
                        boss = None
                        draw_ui()
                        break
                    else:
                        draw_boss(boss)
        
        # Player hit by boss
        if boss and is_collision(player, boss):
            boss.clear()
            boss = None
            lose_life()

    # Enemies
    for e in enemies:
        # horizontal movement
        e.setx(e.xcor() - enemy_speed)
        draw_enemy(e)

        if e.xcor() < player.xcor():
            reset_enemy(e)
            lose_life()
            if game_over:
                break
        elif e.xcor() < -400:
            reset_enemy(e)

        # Bullet hit
        for bullet in bullets[:]:
            if is_collision(bullet, e):
                bullet.hideturtle()
                bullets.remove(bullet)

                if e.size_factor == 0.7:
                    score += 5
                else:
                    score += 10

                reset_enemy(e)
                draw_ui()
                break

        # Player hit
        if is_collision(player, e):
            reset_enemy(e)
            lose_life()
            if game_over:
                break