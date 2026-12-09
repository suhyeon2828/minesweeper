import random
 
ROWS = 8        # 행(가로줄) 수
COLS = 8        # 열(세로줄) 수
MINES = 10      # 지뢰 개수
MINE = -1       # 판에서 지뢰를 나타내는 값
 
# [블록 1] 같은 값으로 채운 ROWS×COLS 2차원 리스트
def make_grid(value):
    grid = []
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            row.append(value)
        grid.append(row)
    return grid
 
# [블록 2] 지뢰 심기 : 칸 번호 0~63 중 MINES개를 뽑아 (행, 열)로 바꾼다
def place_mines(board):
    spots = random.sample(range(ROWS * COLS), MINES)
    for s in spots:
        r = s // COLS          # 몫 = 행
        c = s % COLS           # 나머지 = 열
        board[r][c] = MINE
# [블록 3] (r, c)가 판 안에 있는가?
def in_board(r, c):
    return 0 <= r < ROWS and 0 <= c < COLS
 
# [블록 4] 주변 8칸에 있는 지뢰 수 세기
def count_around(board, r, c):
    count = 0
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            nr = r + dr
            nc = c + dc
            if in_board(nr, nc) and board[nr][nc] == MINE:
                count += 1
    return count
# [블록 5] 판 완성 : 지뢰를 심고, 나머지 칸에 주변 지뢰 수를 채운다
def make_board():
    board = make_grid(0)
    place_mines(board)
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] != MINE:
                board[r][c] = count_around(board, r, c)
    return board
 
# [블록 6] 칸 열기 : 0인 칸이면 주변 8칸도 함께 연다 (한 번만)
def open_cell(board, opened, r, c):
    opened[r][c] = True
    if board[r][c] == 0:
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                nr = r + dr
                nc = c + dc
                if in_board(nr, nc):
                    opened[nr][nc] = True
# [블록 7] 승리 확인 : 지뢰가 아닌 칸이 모두 열렸으면 True
def is_win(board, opened):
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] != MINE and not opened[r][c]:
                return False
    return True
 
# [블록 8] 칸 하나를 화면에 보여 줄 글자로
def cell_text(board, opened, r, c, show_all=False):
    if not opened[r][c] and not show_all:
        return '■'
    if board[r][c] == MINE:
        return '*'
    if board[r][c] == 0:
        return '·'
    return str(board[r][c])
# [블록 9] 연쇄 열기 : 0인 칸이 이어져 있으면 끝까지 연다
def open_chain(board, opened, r, c):
    todo = [(r, c)]                       # 열어야 할 칸 목록
    while len(todo) > 0:
        r, c = todo.pop()                 # 목록에서 하나 꺼내기
        if opened[r][c]:
            continue                      # 이미 열린 칸은 건너뛰기
        opened[r][c] = True
        if board[r][c] == 0:              # 0이면 주변 칸을 목록에 추가
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    nr = r + dr
                    nc = c + dc
                    if in_board(nr, nc) and not opened[nr][nc]:
                        todo.append((nr, nc))
