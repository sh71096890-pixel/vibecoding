import random

import streamlit as st

st.set_page_config(page_title="중앙고 오늘의 점심 & 행운 룰렛")
st.title("중앙고 오늘의 점심 & 행운 룰렛")

mood = st.radio("오늘 기분을 선택해 주세요", ["피곤함", "보통", "최고"])

if st.button("오늘의 추천 뽑기!"):
    menu = random.choice(["제육덮밥", "돈가스", "김치찌개", "불고기", "파스타"])
    cheer = random.choice(["오늘도 충분히 잘하고 있어!", "맛있는 점심 먹고 힘내자!", "행운이 함께하길!"])
    color = random.choice(["빨강", "노랑", "초록", "파랑", "보라"])

    menu_card, cheer_card, color_card = st.columns(3)
    with menu_card.container(border=True):
        st.subheader("오늘의 메뉴")
        st.write(menu)
    with cheer_card.container(border=True):
        st.subheader("응원 한마디")
        st.write(cheer)
    with color_card.container(border=True):
        st.subheader("행운의 색깔")
        st.write(color)

    st.balloons()