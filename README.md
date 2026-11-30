# PNU Business Mate

Streamlit을 활용해 제작한 경영학 개념 학습 챗봇입니다. 외부 AI API가 필요하지 않으며, 사용자가 입력한 질문에 맞춰 8가지 경영학 개념을 설명합니다.

## 로컬 실행

```bash
pip install -r requirements.txt
streamlit run app.py
```

앱 비밀번호는 과제에서 지정한 `pnumis`입니다. 실제 서비스에서는 Streamlit Secrets의 `APP_PASSWORD`로 변경할 수 있습니다.

## 배포

1. 이 폴더의 `app.py`, `requirements.txt`, `.streamlit/config.toml`을 GitHub 저장소에 업로드합니다.
2. https://share.streamlit.io/ 에 로그인하고 **Create app**을 선택합니다.
3. 저장소와 브랜치를 선택하고 진입 파일을 `app.py`로 설정한 뒤 배포합니다.
4. 발급된 `https://...streamlit.app` 주소를 PPT의 링크 칸에 넣고 PDF도 다시 내보냅니다.

## 기능

- 비밀번호 로그인 및 로그아웃
- 채팅 인터페이스와 대화 이력 표시
- 예시 질문 바로 선택
- 기본 개념 설명, 적용 예시 및 확인 문제
- 대화 초기화

> 규칙 기반 학습 데모로서 일반 목적 생성형 AI 챗봇처럼 모든 질문에 답하지는 않습니다.
