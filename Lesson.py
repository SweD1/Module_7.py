
board = [[" " for x in range(3)] for y in range(3)]


def output_board():
    print(f"\n    0   1   2")
    print("  " + "-" * 13)
    for i, row in enumerate(board):
        print(f"{i} | {row[0]} | {row[1]} | {row[2]} |")
        print("  " + "-" * 13)


def check_win(sym):
    # Проверка строк и столбцов
    for i in range(3):
        if all([board[i][j] == sym for j in range(3)]) or \
                all([board[j][i] == sym for j in range(3)]):
            return True
    # Проверка диагоналей
    if (board[0][0] == board[1][1] == board[2][2] == sym) or \
            (board[0][2] == board[1][1] == board[2][0] == sym):
        return True
    return False


def start_game():
    current_player = "X"
    steps = 0

    while True:
        output_board()
        print(f"Ход игрока {current_player}")

        try:
            x, y = map(int, input("Введите координаты: ").split())
        except ValueError:
            print("Ошибка! Введите два числа от 0 до 2.")
            continue

        if x < 0 or x > 2 or y < 0 or y > 2:
            print("Координаты вне диапазона!")
            continue

        if board[x][y] != " ":
            print("Ошибка - клетка уже занята!")
            continue

        board[x][y] = current_player
        steps += 1

        if check_win(current_player):
            output_board()
            print(f"Победил игрок {current_player}!")
            break

        if steps == 9:
            output_board()
            print("Ничья!")
            break

        current_player = "0" if current_player == "X" else "X"


# Запуск игры
start_game()
