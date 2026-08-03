# 조경마루 생산·판매 신고 시스템

FastAPI + SQLite 기반의 생산·판매 신고 관리 웹사이트입니다.

## 주요 기능

- 생산 신고 / 판매 신고 등록
- 국립종자원 / 산림청 구분
- 신고 내역 검색 및 필터
- 신고 수정 및 삭제
- 처리 상태 관리
- 회사 기본정보 저장
- CSV 다운로드
- 대시보드 집계

## 로컬 실행

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

브라우저에서 `http://127.0.0.1:8000` 접속

## Render 배포

1. 이 프로젝트를 GitHub 저장소에 업로드합니다.
2. Render에서 New Blueprint를 선택합니다.
3. GitHub 저장소를 연결합니다.
4. `render.yaml`을 자동 인식하여 배포합니다.

## 주의

무료 Render 서버에서 SQLite 파일은 재배포 또는 서버 재시작 시 유지되지 않을 수 있습니다.
샘플·개발 단계에서는 사용 가능하지만 실제 운영 시 PostgreSQL로 변경하는 것을 권장합니다.
