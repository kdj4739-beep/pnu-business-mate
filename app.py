"""PNU Business Mate: an offline-friendly conversational study assistant."""
import hmac
import re
from datetime import datetime

import streamlit as st

st.set_page_config(page_title="PNU Business Mate", page_icon="💬", layout="centered")

PASSWORD = st.secrets.get("APP_PASSWORD", "pnumis")

LESSONS = {
    "SWOT": ("SWOT 분석", "기업의 내부 요인인 강점(Strength)·약점(Weakness)과 외부 요인인 기회(Opportunity)·위협(Threat)을 구분하는 전략 분석 도구입니다.", "학교 앞 카페라면 '친절한 직원'은 강점, '높은 임대료'는 약점, '시험기간 수요 증가'는 기회, '경쟁 카페 입점'은 위협입니다."),
    "STP": ("STP 전략", "시장세분화(Segmentation), 표적시장 선정(Targeting), 포지셔닝(Positioning)을 순서대로 수행하는 마케팅 전략입니다.", "대학생·직장인 고객을 나눈 다음 대학생을 핵심 고객으로 선정하고 '가성비 좋은 카페'로 자리 잡는 방식입니다."),
    "4P": ("마케팅 4P", "제품(Product), 가격(Price), 유통(Place), 촉진(Promotion)을 조합해 마케팅 실행 방안을 설계하는 틀입니다.", "신메뉴 출시, 3,900원 가격, 대학가 매장 판매, 인스타그램 할인 홍보를 각각 4P로 볼 수 있습니다."),
    "손익분기점": ("손익분기점(BEP)", "총수익과 총비용이 같아 이익이 0이 되는 매출 수준입니다. 판매량 기준 BEP = 고정비 ÷ (단위 판매가격 - 단위 변동비)입니다.", "고정비가 100만 원, 한 잔 가격이 5천 원, 잔당 변동비가 3천 원이면 500잔을 팔아야 손익분기점에 도달합니다."),
    "기회비용": ("기회비용", "하나를 선택하면서 포기한 대안 중 가장 가치 있는 대안의 가치입니다.", "두 시간 아르바이트 대신 공부를 선택했다면, 포기한 아르바이트 수입이 기회비용의 한 예입니다."),
    "WACC": ("가중평균자본비용(WACC)", "기업이 주주와 채권자에게 제공해야 하는 자본조달 비용을 자본 구성비에 따라 가중평균한 값입니다. 기본적으로 자기자본비용과 세후 타인자본비용을 사용합니다.", "자기자본 비중 60%, 비용 10%, 부채 비중 40%, 세후 비용 5%라면 WACC는 8%입니다."),
    "EVA": ("경제적 부가가치(EVA)", "영업을 통해 벌어들인 세후영업이익에서 투하자본에 대한 자본비용을 뺀 값입니다. EVA = 세후영업이익 - (투하자본 × WACC)입니다.", "세후영업이익 1억 원, 투하자본 5억 원, WACC 10%라면 EVA는 5천만 원입니다."),
    "규모의 경제": ("규모의 경제", "생산량이 증가하면서 제품 한 개당 평균 생산비용이 낮아지는 현상입니다.", "대량 생산으로 기계의 고정비를 더 많은 제품에 나눠 부담하는 경우입니다."),
}

ALIASES = {"swot": "SWOT", "스왓": "SWOT", "stp": "STP", "4p": "4P", "마케팅 믹스": "4P", "bep": "손익분기점", "손익 분기점": "손익분기점", "기회비용": "기회비용", "wacc": "WACC", "가중평균자본비용": "WACC", "eva": "EVA", "경제적 부가가치": "EVA", "규모의 경제": "규모의 경제"}


def reply(question: str) -> str:
    q = question.strip().lower()
    if not q:
        return "질문을 입력해 주세요."
    if any(w in q for w in ("안녕", "하이", "hello")):
        return "안녕하세요! 😊 경영학 개념을 쉽고 짧게 설명해 드릴게요. 'SWOT 설명해줘'라고 물어보세요."
    if any(w in q for w in ("목록", "뭐 물어", "추천", "주제", "도움말")):
        return "제가 설명할 수 있는 주제는 **" + ", ".join(LESSONS) + "**입니다. 원하는 개념을 포함해 질문해 주세요."
    for alias in sorted(ALIASES, key=len, reverse=True):
        if alias in q:
            key = ALIASES[alias]
            title, definition, example = LESSONS[key]
            if any(w in q for w in ("문제", "퀴즈")):
                return f"🧠 **{title} 확인 문제**\n\n{definition}\n\n**질문:** 아래 사례를 읽고 어떤 개념이 적용되었는지 스스로 설명해 보세요.\n\n{example}"
            if any(w in q for w in ("공식", "계산")) and key not in ("손익분기점", "WACC", "EVA"):
                return f"**{title}**은(는) 대표적인 단일 계산 공식보다 개념과 적용 과정이 중요합니다.\n\n{definition}\n\n**예시:** {example}"
            return f"### {title}\n\n{definition}\n\n**쉽게 보는 예시**\n\n{example}\n\n더 궁금하면 '{key} 문제 내줘'라고 질문해 보세요."
    if re.search(r"고마워|감사", q):
        return "천만에요! 다음 개념도 편하게 질문해 주세요. 🙌"
    return "아직 학습하지 않은 주제예요. 😅 현재는 **SWOT, STP, 4P, 손익분기점, 기회비용, WACC, EVA, 규모의 경제**에 답할 수 있어요. 왼쪽의 예시 질문을 선택해 보세요."


st.markdown("""<style>
    .block-container{max-width:860px;padding-top:2.5rem}
    h1{letter-spacing:-.04em}
    [data-testid='stChatMessage']{border-radius:16px;padding:14px 18px}
    div.stButton>button{border-radius:12px}
    </style>""", unsafe_allow_html=True)

if not st.session_state.get("authenticated", False):
    st.title("🔐 PNU Business Mate")
    st.write("경영학 개념을 대화로 공부하는 챗봇입니다. 이용하려면 비밀번호를 입력해 주세요.")
    with st.form("login_form"):
        password = st.text_input("비밀번호", type="password")
        submitted = st.form_submit_button("입장하기", use_container_width=True)
    if submitted:
        if hmac.compare_digest(password, PASSWORD):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("비밀번호가 올바르지 않습니다.")
    st.stop()

with st.sidebar:
    st.markdown("## 📚 학습 도우미")
    st.caption("API 키 없이 동작하는 규칙 기반 챗봇")
    st.markdown("**예시 질문**")
    examples = ["SWOT 분석이 뭐야?", "STP 전략 설명해줘", "손익분기점 공식 알려줘", "WACC 쉽게 설명해줘", "EVA 문제 내줘"]
    selected = None
    for i, prompt in enumerate(examples):
        if st.button(prompt, key=f"example_{i}", use_container_width=True):
            selected = prompt
    st.divider()
    if st.button("🗑️ 대화 초기화", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    if st.button("🚪 로그아웃", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.messages = []
        st.rerun()

st.title("💬 PNU Business Mate")
st.caption("경영학 개념을 일상적인 예시로 배우는 대화형 웹 애플리케이션")
st.info("SWOT, STP, 4P, 손익분기점, WACC 등 8개 주제를 질문할 수 있습니다.")
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "안녕하세요! 어떤 경영학 개념이 궁금하신가요? 😊"}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

typed = st.chat_input("예: SWOT 분석을 쉽게 설명해줘")
question = selected or typed
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    st.session_state.messages.append({"role": "assistant", "content": reply(question)})
    st.rerun()

st.caption(f"학습용 데모 · {datetime.now().year} · 입력한 질문은 현재 접속 세션에서만 유지됩니다.")
