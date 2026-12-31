import random
import streamlit as st

st.set_page_config(page_title="영어 단어 퀴즈", page_icon="📖", layout="centered")

# 추가 기능 2: 난이도별 단어 15개
BANK = {
    "쉬움": {
        "apple": "사과", "library": "도서관", "weather": "날씨",
        "journey": "여행", "honest": "정직한", "river": "강",
        "window": "창문", "garden": "정원", "mirror": "거울",
        "ticket": "표", "cloud": "구름", "kind": "친절한",
        "hungry": "배고픈", "quiet": "조용한", "heavy": "무거운",
    },
    "보통": {
        "improve": "향상시키다", "prepare": "준비하다", "compare": "비교하다",
        "protect": "보호하다", "decide": "결정하다", "reduce": "줄이다",
        "discover": "발견하다", "suggest": "제안하다", "explain": "설명하다",
        "include": "포함하다", "borrow": "빌리다", "avoid": "피하다",
        "achieve": "달성하다", "support": "지원하다", "predict": "예측하다",
    },
    "어려움": {
        "ambiguous": "모호한", "inevitable": "불가피한", "scarce": "부족한",
        "reluctant": "꺼리는", "feasible": "실현 가능한", "subtle": "미묘한",
        "meticulous": "꼼꼼한", "arbitrary": "자의적인", "obsolete": "시대에 뒤떨어진",
        "plausible": "그럴듯한", "temporary": "일시적인", "impartial": "공정한",
        "fragile": "깨지기 쉬운", "resilient": "회복력이 강한", "immense": "막대한",
    },
}


def start(wrong=None):
    # 일반 퀴즈는 5개, 복습은 직전에 틀린 단어만 출제
    words = BANK[st.session_state.level]
    targets = random.sample(list(words), 5) if wrong is None else list(wrong)
    random.shuffle(targets)
    questions = []

    for word in targets:
        answer = words[word]
        others = [v for v in words.values() if v != answer]
        options = [answer] + random.sample(others, 3)
        random.shuffle(options)
        questions.append((word, answer, options))

    st.session_state.round_id = st.session_state.get("round_id", 0) + 1
    st.session_state.quiz_level = st.session_state.level
    st.session_state.vocab_game = {
        "questions": questions, "index": 0, "score": 0,
        "choice": None, "wrong": [], "review": wrong is not None,
    }


def check(key):
    game = st.session_state.vocab_game
    choice = st.session_state.get(key)
    if choice is None or game["choice"] is not None:
        return

    game["choice"] = choice
    word, answer, _ = game["questions"][game["index"]]
    if choice == answer:
        game["score"] += 1
    else:
        game["wrong"].append(word)


def advance():
    game = st.session_state.vocab_game
    if game["choice"] is not None:
        game["index"] += 1
        game["choice"] = None


st.title("📖 영어 단어 퀴즈")

# 추가 기능 2: 난이도를 바꾸면 새 퀴즈 시작
# 다른 앱을 보다가 돌아와도 문제와 난이도를 일치시킵니다.
if "level" not in st.session_state:
    st.session_state.level = st.session_state.get("quiz_level", "쉬움")
level = st.radio("난이도", list(BANK), horizontal=True, key="level", on_change=start)
st.caption("난이도를 바꾸면 현재 기록이 초기화되고 5문제가 새로 나옵니다.")

if "vocab_game" not in st.session_state:
    start()

game = st.session_state.vocab_game
i = game["index"]
total = len(game["questions"])
score = game["score"]
choice = game["choice"]
mode = "오답 복습" if game["review"] else "단어 퀴즈"

if i == total:
    st.progress(1.0)
    st.subheader(f"{level} · {mode} 결과")
    st.metric("맞힌 문제", f"{score} / {total}")

    # 추가 기능 1: 오답 복습
    wrong = game["wrong"]
    if wrong:
        st.write("틀린 단어", " · ".join(wrong))
        st.button(
            f"틀린 단어만 다시 풀기 ({len(wrong)}개)",
            on_click=start, args=(wrong,), type="primary", width="stretch"
        )
    else:
        st.success("모두 맞혔어요! 🎉")

    st.button("새 문제 5개 풀기", on_click=start, width="stretch")

else:
    word, answer, options = game["questions"][i]
    st.caption(f"{mode} · 문제 {i + 1} / {total} · 현재 점수 {score}점")
    st.progress((i + int(choice is not None)) / total)

    with st.container(border=True):
        st.header(word)
        if choice is None:
            key = f"word_{st.session_state.round_id}_{i}"
            selected = st.radio("알맞은 뜻을 고르세요.", options, index=None, key=key)
            st.button(
                "확인", on_click=check, args=(key,), disabled=selected is None,
                type="primary", width="stretch"
            )
        else:
            if choice == answer:
                st.success(f"정답이에요! {word}의 뜻은 ‘{answer}’입니다.")
            else:
                st.write(f"내가 고른 답: {choice}")
                st.error(f"오답입니다. {word}의 뜻은 ‘{answer}’입니다.")

            label = "결과 보기" if i == total - 1 else "다음 문제"
            st.button(label, on_click=advance, type="primary", width="stretch")
