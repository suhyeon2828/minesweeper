from mine_utils import *
 
board = make_board()
opened = make_grid(False)
 
def show(show_all=False):
    print()
    print('   0 1 2 3 4 5 6 7')                         # 열 번호
    for r in range(ROWS):
        line = []
        for c in range(COLS):
            line.append(cell_text(board, opened, r, c, show_all))
        print(f"{r}  {' '.join(line)}")                    # 행 번호 + 공백 2칸 + 한 줄
 
print(f'지뢰찾기 — {ROWS}×{COLS} 판, 지뢰 {MINES}개')
print('행과 열 번호를 띄어 쓰세요. 예) 3 5')
while True:
    show()
    try:
        text = input('열 칸 (행 열) : ').split()
        r = int(text[0])
        c = int(text[1])
    except (ValueError, IndexError):
        print('숫자 두 개를 띄어 쓰세요. 예) 3 5')
        continue
    if not in_board(r, c):
        print(f'0~{ROWS - 1} 사이로 입력하세요.')
        continue
    if opened[r][c]:
        print('이미 열린 칸입니다.')
        continue
 
    open_cell(board, opened, r, c)
    if board[r][c] == MINE:
        show(True)
        print('지뢰를 밟았습니다! 게임 끝')
        break
    if is_win(board, opened):
        show(True)
        print('지뢰를 모두 피했습니다! 승리!')
        break
