"""실행 명령  python -m streamlit run app.py"""
from pathlib import Path
from base64 import b64encode
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="JUN의 디지털 공간", page_icon="🪐", layout="wide")

# 앱마다 같은 색과 글꼴을 쓰며, 모바일에서는 열을 한 줄씩 쌓습니다.
st.html("""
<style>
.stMainBlockContainer {max-width: 1210px; padding-top: 5.6rem; padding-bottom: 4rem}
.stApp {color:#e6edf5;background:radial-gradient(ellipse 90% 540px at 75% 0%,#122743 0%, transparent 85%),#091221}
.stApp header {background:#091221f5}
.stApp h1,.stApp h2,.stApp h3, .stApp p {word-break:keep-all; overflow-wrap:anywhere}
.stApp h1,.stApp h2,.stApp h3 {color:#e6edf5;letter-spacing:-.035em}
.jun {display:flex; align-items:center; gap:19px; margin-bottom:14px}
.jun img {border-radius:50%; width:80px; height:80px; border:2px solid #86d4ff60; object-fit:cover}
.jun h1 {font-size:clamp(24px,3vw,34px);padding:0; margin:0 0 5px;line-height:1.2}
.jun p,.synopsis {color:#bdcce2; font-size:16px;line-height:1.7;margin:0}
.st-key-screening {padding:20px; border:1px solid #304564; background:#101e33; border-radius:22px}
.st-key-screening video {border-radius:12px;display:block}
.kicker {color:#89dcff; font-weight:700;font-size:14px;letter-spacing:0.03em;margin:0 0 10px}
.film {font-size:clamp(25px,2.45vw,34px);line-height:1.28;font-weight:800;letter-spacing:-.04em; margin-bottom:14px}
.st-key-screening [data-testid="stPageLink"] a {background:#96dfff;color:#09182a;border-radius:10px;font-weight:700;padding:10px 14px;justify-content:center}
.st-key-screening [data-testid="stPageLink"] a * {color:#09182a!important;font-weight:700}
.st-key-screening [data-testid="stPageLink"] a:hover {background:#b7eaff}
div[class*="st-key-tool_"] {background:#112038; border-color:#2d4260;border-radius:16px}
div[class*="st-key-tool_"] [data-testid="stPageLink"] a * {color:#92dcff!important}
div[class*="st-key-tool_"] [data-testid="stPageLink"] a {color:#92dcff; padding-left:0; font-weight:600}
.toolhead {font-size:20px;font-weight:700;letter-spacing:-.04em;display:flex;align-items:center;gap:11px}
.toolhead span {display:grid;place-items:center;width:38px;height:38px;border-radius:11px;background:#253955}
@media(max-width:750px){
.stMainBlockContainer {padding:4.6rem 1rem 2rem}
.jun {gap:12px;align-items:flex-start;margin:8px 0}
.jun img {width:54px;height:54px}
.jun p,.synopsis {font-size:14px}
.st-key-screening {padding:12px}
.kicker {margin:0 0 6px}
.film {margin-bottom:8px}
}
</style>
""")


def home():
    profile = ROOT / "profile.png"
    avatar = ""
    if profile.is_file():
        avatar = f'<img alt="JUN의 프로필 그림" src="data:image/png;base64,{encoded(profile)}">'
    st.html(f"""<div class="jun">{avatar}<div>
    <h1>JUN의 디지털 공간</h1>
    <p>전자공학을 전공하고 있습니다. AI와 반도체에 관심이 많고, 새로운 기술을 직접 써 보는 걸 좋아합니다.</p>
    </div></div>""")

    with st.container(key="screening"):
        player, detail = st.columns([1.72, 1], gap="medium", vertical_alignment="center")
        with player:
            video = ROOT / "my_video.mp4"
            if video.is_file():
                st.video(str(video))
                st.caption("AI(Google Flow)로 만든 영상입니다.")
            else:
                st.info("app.py와 같은 폴더에 my_video.mp4를 넣어 주세요.")
        with detail:
            st.html("""<div class="kicker">내가 만든 영상　·　24초</div>
            <div class="film">포포의 첫 우주여행</div>
            <div class="synopsis">빨간 버튼을 꾹 누르자 우주선이 떠올라요. 달에 도착한 포포는 누구에게 손을 흔들까요?</div>""")
            st.page_link(gallery, label="포스터와 장면 보기", icon=":material/photo_library:", width="stretch")

    st.subheader("내가 만든 앱")
    tools = [
        (menu, "🍽️", "오늘 뭐 먹지?", "먹고 싶은 음식 종류를 고르면 메뉴를 사진과 함께 추천해요."),
        (updown, "🎯", "업다운 게임", "1부터 100 사이의 숫자를 일곱 번 안에 맞혀 보세요."),
        (quiz, "📖", "영어 단어 퀴즈", "난이도를 골라 다섯 문제를 풀고 틀린 단어만 복습해요."),
    ]
    for i, (col, (page, icon, title, description)) in enumerate(zip(st.columns(3), tools)):
        with col.container(border=True, key=f"tool_{i}"):
            st.html(f'<div class="toolhead"><span>{icon}</span>{title}</div>')
            st.write(description)
            st.page_link(page, label="앱 열기", icon=":material/arrow_forward:", width="stretch")

    st.divider()
    left, right = st.columns([1.72, 1], gap="medium")
    with left:
        st.subheader("내가 좋아하는 영상")
        video_url = "https://www.youtube.com/watch?v=bAXxxmXCk1o"
        
        st.link_button("유튜브에서 보기 ↗", video_url)
    with right:
        st.subheader("취미")
        st.write("🎮 게임　 ·　 🤖 AI 활용　 ·　 🏙️ 건축 영상 시청")
        st.subheader("오늘의 기분")
        messages = {
            "최고": "🤩 오늘 가장 신났던 순간은 언제였나요?",
            "좋음": "😊 이 기분에 어울리는 노래 한 곡 어때요?",
            "보통": "🙂 오늘은 평소처럼 천천히 가도 좋아요.",
            "피곤함": "😴 잠깐 화면에서 눈을 떼고 기지개를 켜 보세요.",
            "속상함": "🌿 속상한 날이군요. 잠시 쉬어 가도 괜찮아요."
        }

        mood = st.selectbox("지금 기분이 어떤가요?", list(messages), index=2)
        st.info(messages[mood])


@st.cache_data(show_spinner=False)
def encoded(path):
    return b64encode(path.read_bytes()).decode("ascii")


# 파일이 빠져도 나머지 페이지를 볼 수 있도록 존재하는 페이지만 연결합니다.
def missing():
    st.info("페이지 파일이 없어요. pages 폴더도 함께 올려 주세요.")
    st.page_link(home_page, label="홈으로 돌아가기")


def make_page(filename, title, icon):
    target = ROOT / "pages" / filename
    return st.Page(target if target.is_file() else missing,
                   title=title, icon=icon, url_path=target.stem)


home_page = st.Page(home, title="홈", icon=":material/home:", default=True)
gallery = make_page("gallery.py", "갤러리", ":material/photo_library:")
menu = make_page("menu.py", "메뉴 추천기", ":material/restaurant:")
updown = make_page("updown.py", "업다운 게임", ":material/swap_vert:")
quiz = make_page("my_app.py", "영어 단어 퀴즈", ":material/menu_book:")
page = st.navigation([home_page, gallery, menu, updown, quiz], position="top")
page.run()
if page != home_page:
    st.divider()
    st.page_link(home_page, label="홈으로 돌아가기", icon=":material/arrow_back:")
