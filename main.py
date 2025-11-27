# define needed structures
board = []
rows, cols = 0, 0
clicks = 0

def count_mines(x: int, y: int):
    """
    :param y: int
    :param x: int
    """
    if x < 0 or x >= rows or y < 0 or y >= cols: return
    if board[x][y] != '.': return

    surroundings = 0
    # if board[x - 1][y - 1] == 'M': surroundings += 1
    # if board[x - 1][y] == 'M': surroundings += 1
    # if board[x - 1][y + 1] == 'M': surroundings += 1
    # if board[x][y - 1] == 'M': surroundings += 1
    # if board[x][y + 1] == 'M': surroundings += 1
    # if board[x + 1][y - 1] == 'M': surroundings += 1
    # if board[x + 1][y] == 'M': surroundings += 1
    # if board[x + 1][y + 1] == 'M': surroundings += 1
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and board[nx][ny] == 'M':
                surroundings += 1


    board[x][y] = str(surroundings)

    if surroundings == 0:
        count_mines(x - 1, y - 1)
        count_mines(x - 1, y)
        count_mines(x - 1, y + 1)
        count_mines(x, y - 1)
        count_mines(x, y + 1)
        count_mines(x + 1, y - 1)
        count_mines(x + 1, y)
        count_mines(x + 1, y + 1)

# let's read the input
rows, cols = map(int, input().split())
for i in range(rows):
    row = input().split()
    board.append(row)

clicks = int(input())
for _ in range(clicks):
    click_x, click_y = map(int, input().split())
    click_x -= 1
    click_y -= 1

    if board[click_x][click_y] == 'M':
        board[click_x][click_y] = 'X'
        break

    count_mines(click_x, click_y)

print('\n')
print('\n'.join([''.join(row) for row in board]))