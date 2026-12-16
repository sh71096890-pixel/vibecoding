import streamlit as st

st.title("학습 시간 기록")
subjects = ["국어", "영어", "수학", "탐구"]

if "study_minutes" not in st.session_state:
    st.session_state.study_minutes = {subject: 0 for subject in subjects}

subject = st.selectbox("과목 선택", subjects)
minutes = st.slider("공부 시간 (분)", 10, 120, 10, step=10)

if st.button("기록 추가"):
    st.session_state.study_minutes[subject] += minutes
    st.success(f"{subject} {minutes}분을 기록했습니다.")

total_minutes = sum(st.session_state.study_minutes.values())
st.metric("총 공부 시간", f"{total_minutes}분")
st.bar_chart(st.session_state.study_minutes)