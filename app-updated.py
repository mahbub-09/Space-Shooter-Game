import turtle
import random
import time

# Screen setup
screen = turtle.Screen()
screen.title("Car Dodging Game - 4 Lanes")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

# Draw road with lane markers
road = turtle.Turtle()
road.hideturtle()
road.penup()
road.color("white")

# Draw vertical lane divider lines (dots)
lane_positions = [-150, -50, 50, 150]

for y in range(-300, 300, 30):
    # Lane divider between -150 and -50
    road.goto(-100, y)
    road.write(".", align="center", font=("Arial", 10, "normal"))
    
    # Lane divider between -50 and 50
    road.goto(0, y)
    road.write(".", align="center", font=("Arial", 10, "normal"))
    
    # Lane divider between 50 and 150
    road.goto(100, y)
    road.write(".", align="center", font=("Arial", 10, "normal"))

# Player car
player = turtle.Turtle()
player.shape("square")
player.color("blue")
player.shapesize(stretch_wid=2, stretch_len=1)
player.penup()
player.goto(0, -250)

# Enemy cars list
enemies = []

# Car colors and sizes
car_colors = ["red", "orange", "yellow", "green", "cyan", "magenta", "white", "pink"]
car_sizes = [(1.5, 0.8), (2, 1), (2.5, 1.2), (1.8, 0.9)]

# Create enemy
def create_enemy():
    enemy = turtle.Turtle()
    
    # Randomly select color, size, and shape
    color = random.choice(car_colors)
    size_wid, size_len = random.choice(car_sizes)
    shape = random.choice(["square", "circle"])
    
    enemy.shape(shape)
    enemy.color(color)
    enemy.shapesize(stretch_wid=size_wid, stretch_len=size_len)
    enemy.penup()
    
    # Store size for collision detection
    enemy.size_wid = size_wid
    enemy.size_len = size_len

    lanes = [-150, -50, 50, 150]
    enemy.goto(random.choice(lanes), 300)
    enemies.append(enemy)

# Movement controls
def move_left():
    x = player.xcor()
    current_lane_idx = lane_positions.index(player.xcor()) if player.xcor() in lane_positions else 0
    if current_lane_idx > 0:
        player.setx(lane_positions[current_lane_idx - 1])

def move_right():
    x = player.xcor()
    current_lane_idx = lane_positions.index(player.xcor()) if player.xcor() in lane_positions else 0
    if current_lane_idx < len(lane_positions) - 1:
        player.setx(lane_positions[current_lane_idx + 1])

screen.listen()
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")

# Score and speed tracking
score = 0
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.color("white")
score_display.goto(-250, 260)

speed_display = turtle.Turtle()
speed_display.hideturtle()
speed_display.penup()
speed_display.color("cyan")
speed_display.goto(100, 260)

milestone_display = turtle.Turtle()
milestone_display.hideturtle()
milestone_display.penup()
milestone_display.color("yellow")
milestone_display.goto(0, 260)

def update_score():
    score_display.clear()
    score_display.write(f"Score: {score}", align="left", font=("Arial", 16, "bold"))

def update_speed():
    speed_display.clear()
    speed_display.write(f"Speed: {enemy_speed:.1f}", align="right", font=("Arial", 16, "bold"))

def calculate_speed(current_score):
    initial_speed = 5
    max_speed = initial_speed * 3  # 3x initial speed = 15
    
    if current_score < 50:
        return initial_speed
    elif current_score >= 300:
        return max_speed
    else:
        # Calculate speed in discrete steps for every 50 points
        # Between 50 and 300, increase speed proportionally
        milestone_count = current_score // 50  # How many 50-point milestones reached
        max_milestones = 300 // 50  # = 6 milestones total
        speed_per_milestone = (max_speed - initial_speed) / max_milestones
        return initial_speed + (speed_per_milestone * milestone_count)

def show_milestone(current_score):
    milestone_display.clear()
    if current_score >= 300:
        milestone_display.write(f"Max Speed Reached!", align="center", font=("Arial", 14, "bold"))
    else:
        milestone_display.write(f"Milestone +50 Score!", align="center", font=("Arial", 14, "bold"))
    screen.update()
    time.sleep(0.5)
    milestone_display.clear()

# Game over display
def game_over():
    over = turtle.Turtle()
    over.hideturtle()
    over.color("red")
    over.goto(0, 0)
    over.write("GAME OVER", align="center", font=("Arial", 32, "bold"))
    
    final_score = turtle.Turtle()
    final_score.hideturtle()
    final_score.color("white")
    final_score.goto(0, -40)
    final_score.write(f"Final Score: {score}", align="center", font=("Arial", 20, "normal"))

# Main game loop
enemy_speed = 5
spawn_timer = 0
game_running = True
last_milestone = 0  # Track last milestone shown

while game_running:
    screen.update()
    time.sleep(0.02)

    spawn_timer += 1

    # Spawn enemy
    if spawn_timer > 30:
        create_enemy()
        spawn_timer = 0

    # Move enemies
    for enemy in enemies:
        enemy.sety(enemy.ycor() - enemy_speed)

        # Collision detection - adapt to car size
        collision_distance = 15 + (enemy.size_wid + enemy.size_len) * 3
        if enemy.distance(player) < collision_distance:
            game_running = False
            game_over()

        # Remove off-screen enemies
        if enemy.ycor() < -300:
            enemy.hideturtle()
            enemies.remove(enemy)
            score += 1
            
            # Update speed based on score
            enemy_speed = calculate_speed(score)
            
            # Check for milestone every 50 score
            if score >= 50 and score % 50 == 0 and score != last_milestone:
                show_milestone(score)
                last_milestone = score
            
            update_score()
            update_speed()

# Keep window open
turtle.done()