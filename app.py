
import streamlit as st

st.title("안녕하세요, 스트림릿 사용자 여러분 👋")
st.markdown("여기는 여러분이 Streamlit을 체험하고 즐길 수 있는 놀이터입니다.")

if st.button("풍선을 보내세요!"):
    st.balloons()
