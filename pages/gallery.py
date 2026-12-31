"""images 폴더의 작품을 파일 이름순으로 표시합니다."""
from pathlib import Path
from base64 import b64encode
import streamlit as st

folder = Path(__file__).resolve().parent.parent / "images"
formats = {".png", ".jpg", ".jpeg", ".webp"}
files = sorted(p for p in folder.glob("*") if p.is_file() and p.suffix.lower() in formats)
st.title("포포의 첫 우주여행")
st.caption("갤러리　·　AI로 만든 장면과 영화 포스터입니다.")
if not files:
    st.info("아직 그림이 없어요. images 폴더에 PNG, JPG 또는 WebP 그림을 넣어 주세요.")
else:
    for start in range(0, len(files), 3):
        for col, path in zip(st.columns(3), files[start:start+3]):
            with col:
                if path.name == "04_poster.webp":
                    # 원본 위에 웹 글자로 제목을 배치합니다.
                    src = b64encode(path.read_bytes()).decode("ascii")
                    st.html(f"""
                    <div style="position:relative;container-type:inline-size">
                      <img src="data:image/webp;base64,{src}" alt="달 위의 포포" style="display:block;width:100%;border-radius:12px">
                      <div style="position:absolute;top:6%;left:0;width:100%;text-align:center;color:white;line-height:1.14;font-weight:800;font-size:10cqw;letter-spacing:-.055em">
                       <span style="color:#ffbf79">포포</span>의 첫<br>우주여행
                       <div style="margin-top:4cqw;font-size:3cqw;letter-spacing:.22em">A FILM BY JUN</div>
                      </div>
                    </div>""")
                    st.caption(path.name)
                else:
                    try:
                        st.image(str(path), caption=path.name, width="stretch")
                    except (OSError, ValueError):
                        st.warning(f"{path.name} 그림을 읽을 수 없어요.")
