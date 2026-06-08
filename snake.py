import random

width = 20
height = 10

snake_x = width // 2
snake_y = height // 2

food_x = random.randint(0, width - 1)
food_y = random.randint(0, height - 1)

score = 0

print("🐍 SIMPLE SNAKE GAME 🐍")
print("Controls:")
print("W = Up | S = Down | A = Left | D = Right | Q = Quit")

while True:
    # Draw board
    for y in range(height):
        for x in range(width):
            if x == snake_x and y == snake_y:
                print("S", end=" ")
            elif x == food_x and y == food_y:
                print("F", end=" ")
            else:
                print(".", end=" ")
        print()

    print("Score:", score)

    move = input("Enter move: ").lower()

    if move == "q":
        print("Game Over!")
        break
    elif move == "w":
        snake_y -= 1
    elif move == "s":
        snake_y += 1
    elif move == "a":
        snake_x -= 1
    elif move == "d":
        snake_x += 1
    else:
        print("Invalid input!")
        continue

    # Check wall hit
    if snake_x < 0 or snake_x >= width or snake_y < 0 or snake_y >= height:
        print("💥 You hit the wall!")
        print("Final Score:", score)
        break

    # Eat food
    if snake_x == food_x and snake_y == food_y:
        score += 1
        food_x = random.randint(0, width - 1)
        food_y = random.randint(0, height - 1)

    print("\n" * 2)
