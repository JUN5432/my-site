import random
import streamlit as st

st.set_page_config(page_title="UP DOWN", page_icon="🎯", layout="centered")
MAX_NUMBER = 100
MAX_TRIES = 7


def reset_game():
    st.session_state.answer = random.randint(1, MAX_NUMBER)
    st.session_state.history = []
    st.session_state.finished = False
    st.session_state.message = ""
    st.session_state.guess = 1


def check_answer():
    state = st.session_state
    if state.finished:
        return
    guess = state.guess
    if guess < state.answer:
        result = "UP ⬆️"
    elif guess > state.answer:
        result = "DOWN ⬇️"
    else:
        result = "정답 🎉"
        state.finished = True

    state.history.append((guess, result))
    state.message = result
    if len(state.history) >= MAX_TRIES:
        state.finished = True


if "answer" not in st.session_state:
    reset_game()

st.title("🎯 UP & DOWN")
st.caption(f"1부터 {MAX_NUMBER}까지의 숫자를 맞혀보세요.")
st.divider()
remaining = MAX_TRIES - len(st.session_state.history)
col1, col2 = st.columns(2)
col1.metric("남은 기회", f"{remaining}회")
col2.metric("도전 횟수", f"{len(st.session_state.history)}회")
st.progress(remaining / MAX_TRIES)

st.number_input("예상하는 숫자를 입력하세요.", min_value=1, max_value=MAX_NUMBER,
                step=1, key="guess", disabled=st.session_state.finished)
st.button("확인", type="primary", width="stretch",
          on_click=check_answer, disabled=st.session_state.finished)

if st.session_state.message == "정답 🎉":
    st.success("🎉 정답입니다! 축하합니다!")
elif st.session_state.finished:
    st.error(f"게임 종료! 정답은 {st.session_state.answer}였습니다.")
elif st.session_state.message == "UP ⬆️":
    st.info("⬆️ UP! 더 큰 숫자입니다.")
elif st.session_state.message == "DOWN ⬇️":
    st.warning("⬇️ DOWN! 더 작은 숫자입니다.")

st.button("🔄 다시 하기", width="stretch", on_click=reset_game)

if st.session_state.history:
    st.divider()
    st.subheader("📋 도전 기록")
    for i, (number, result) in enumerate(st.session_state.history, 1):
        st.write(f"{i}번째 도전　|　{number}　|　{result}")
