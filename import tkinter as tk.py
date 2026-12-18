import tkinter as tk
import random

# Game Settings
WIDTH = 600
HEIGHT = 400
SPACE = 20
SPEED = 120

root = tk.Tk()
root.title("Snake Game - Food and Bomb Challenge")

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="black"
)
canvas.pack()

score = 0
direction = "Right"
game_over = False
snake = []
food = None
bomb = None
timer = None


# Generate random position
def random_position():
    return (
        random.randrange(0, WIDTH, SPACE),
        random.randrange(0, HEIGHT, SPACE)
    )


# Place food or bomb in an empty space
def empty_position():
    occupied = set(snake)

    if food is not None:
        occupied.add(food)

    if bomb is not None:
        occupied.add(bomb)

    positions = [
        (x, y)
        for x in range(0, WIDTH, SPACE)
        for y in range(0, HEIGHT, SPACE)
        if (x, y) not in occupied
    ]

    return random.choice(positions) if positions else None


# Change direction
def change_direction(event):
    global direction

    if game_over:
        return

    key = event.keysym

    opposites = {
        "Up": "Down",
        "Down": "Up",
        "Left": "Right",
        "Right": "Left"
    }

    if key in opposites:
        if key != opposites[direction]:
            direction = key


# Draw everything
def draw():
    canvas.delete("all")

    # Draw Snake
    for i, (x, y) in enumerate(snake):
        color = "lime" if i == 0 else "green"

        canvas.create_rectangle(
            x, y,
            x + SPACE, y + SPACE,
            fill=color,
            outline="black"
        )

    # Draw Food
    if food is not None:
        x, y = food
        canvas.create_oval(
            x, y,
            x + SPACE, y + SPACE,
            fill="red"
        )

    # Draw Bomb
    if bomb is not None:
        x, y = bomb
        canvas.create_oval(
            x, y,
            x + SPACE, y + SPACE,
            fill="gray",
            outline="orange",
            width=3
        )

    # Display Score
    canvas.create_text(
        80, 20,
        text=f"Score: {score}",
        fill="white",
        font=("Arial", 16)
    )

    canvas.create_text(
        470, 20,
        text="Red = Food | Gray = Bomb",
        fill="white",
        font=("Arial", 10)
    )


# End Game
def end_game():
    global game_over, timer

    game_over = True
    timer = None
    draw()

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2,
        text="GAME OVER",
        fill="red",
        font=("Arial", 30, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 40,
        text="Press R to Restart",
        fill="white",
        font=("Arial", 16)
    )


# Main Game Logic
def move():
    global snake, food, bomb, score, timer

    if game_over:
        return

    head_x, head_y = snake[0]

    if direction == "Up":
        head_y -= SPACE
    elif direction == "Down":
        head_y += SPACE
    elif direction == "Left":
        head_x -= SPACE
    elif direction == "Right":
        head_x += SPACE

    new_head = (head_x, head_y)

    # Wall collision
    if (
        head_x < 0 or head_x >= WIDTH
        or head_y < 0 or head_y >= HEIGHT
    ):
        end_game()
        return

    eating_food = new_head == food

    # Check self collision
    # Moving into the old tail is safe
    body = snake if eating_food else snake[:-1]

    if new_head in body:
        end_game()
        return

    # Move Snake
    snake.insert(0, new_head)

    if eating_food:
        score += 10
        food = None
    else:
        snake.pop()

    # Bomb collision
    if new_head == bomb:
        # Keep half of the snake, rounded up
        new_length = max(1, (len(snake) + 1) // 2)
        snake = snake[:new_length]
        bomb = None

    # Generate new food
    if food is None:
        food = empty_position()

    # Generate new bomb
    if bomb is None:
        bomb = empty_position()

    draw()

    if food is None and bomb is None:
        end_game()
        return

    timer = root.after(SPEED, move)


# Start or Restart
def start_game():
    global snake, food, bomb
    global score, direction, game_over, timer

    if timer is not None:
        root.after_cancel(timer)
        timer = None

    snake = [
        (100, 100),
        (80, 100),
        (60, 100)
    ]

    direction = "Right"
    score = 0
    game_over = False

    food = None
    bomb = None

    food = empty_position()
    bomb = empty_position()

    draw()
    timer = root.after(SPEED, move)


# Keyboard Controls
def key_press(event):
    if event.keysym.lower() == "r" and game_over:
        start_game()
    else:
        change_direction(event)


root.bind("<KeyPress>", key_press)

start_game()

root.mainloop()