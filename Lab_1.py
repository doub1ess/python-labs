from collections import deque
import random

print("ИГРА СОСИСКА")
numbers = [random.randint(1, 100) for _ in range(20)]

sosiska = deque(numbers)
computer_score = 0
player_score = 0


while sosiska:
    # Ход ПК
    left = sosiska[0]
    right = sosiska[-1]

    if left >= right:
        computer_score += sosiska.popleft()
        move = 1
    else:
        computer_score += sosiska.pop()
        move = 2

    if not sosiska:
        break
    print(f"Компьютер сделал ход {move}.")
    print(list(sosiska))

    # Мой ход
    pick = int(input("1 - Взять слева, 2 - Взять справа\n"))

    if pick == 1:
        player_score += sosiska.popleft()
    else:
        player_score += sosiska.pop()

print(f'Конец игры')
if player_score > computer_score:
    print(f'Ты выиграл со счетом {player_score} : {computer_score}')
elif computer_score > player_score:
    print(f'Ты проиграл со счетом {computer_score} : {player_score}')
else:
    print(f'Ничья со счетом {player_score} : {computer_score}')

