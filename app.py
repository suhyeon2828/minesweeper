import streamlit as st
import pandas as pd
from mine_utils import *
 
 
def new_game():
    st.session_state.board = make_board()
    st.session_state.opened = make_grid(False)
    st.session_state.result = ''               # '', '승리', '패배'
 
 
if 'board' not in st.session_state:            # 처음 접속했을 때만
    new_game()
    st.session_state.record = {'승리': 0, '패배': 0}
 
st.title('💣 지뢰찾기')
st.caption(f'{ROWS}×{COLS} 판 · 지뢰 {MINES}개 · 지뢰가 아닌 칸을 모두 열면 승리!')
 
board = st.session_state.board
opened = st.session_state.opened
done = st.session_state.result != ''
for r in range(ROWS):                          # ① 판 그리기
    cols = st.columns(COLS)
    for c in range(COLS):
        key = f'{r}-{c}'
        if opened[r][c] or done:               # 열린 칸 (끝나면 전부 공개)
            text = cell_text(board, opened, r, c, True)
            if text == '*':
                text = '💣'
            cols[c].button(text, key=key, disabled=True, use_container_width=True)
        elif cols[c].button('　', key=key, type='primary', use_container_width=True):
            open_cell(board, opened, r, c)     # ② 닫힌 칸을 누르면 열고 판정
            if board[r][c] == MINE:
                st.session_state.result = '패배'
            elif is_win(board, opened):
                st.session_state.result = '승리'
            if st.session_state.result != '':
                st.session_state.record[st.session_state.result] += 1
            st.rerun()
if st.session_state.result == '패배':          # ③ 결과와 새 게임
    st.error('💥 지뢰를 밟았습니다!')
if st.session_state.result == '승리':
    st.success('🎉 승리! 지뢰를 모두 피했습니다.')
    st.balloons()
if done and st.button('새 게임'):
    new_game()
    st.rerun()
 
st.subheader('📊 전적')                         # ④ 전적 그래프
record = st.session_state.record
total = record['승리'] + record['패배']
if total == 0:
    st.caption('아직 끝난 게임이 없습니다.')
else:
    st.bar_chart(pd.Series(record, name='횟수'))
    st.metric('승률', f"{record['승리'] / total * 100:.0f}%")