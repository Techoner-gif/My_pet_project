import random
running = True
while running:
    answer = input()
    print(random.randint(1, 100))
    if answer.strip().lower() == "exit":
        running = False
        break