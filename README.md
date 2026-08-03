# 조경마루 생산·판매 신고 시스템

FastAPI + PostgreSQL 기반 서버형 웹사이트입니다.

## 현재 기능

- 생산 신고 / 판매 신고 등록
- 국립종자원 / 산림청 구분
- 신고내역 조회, 검색, 수정, 삭제
- 처리상태 관리
- 회사정보 저장
- CSV 다운로드
- 대시보드 집계
- Render PostgreSQL 연동

## Render 배포

저장소 최상단에 다음 파일이 있어야 합니다.

```text
app/
requirements.txt
render.yaml
README.md
.gitignore
```

GitHub에 Push하면 Render Blueprint가 다음 두 자원을 생성합니다.

1. `jogyeongmaru-report` 무료 웹서비스
2. `jogyeongmaru-report-db` 무료 PostgreSQL 데이터베이스

웹서비스의 `DATABASE_URL`은 PostgreSQL 연결주소로 자동 설정됩니다.

## 기존 Blueprint 수정 시

기존 SQLite Blueprint를 이미 만들었다면:

1. GitHub 저장소 파일을 이 버전으로 덮어씁니다.
2. Commit 후 Push합니다.
3. Render의 Blueprint 화면에서 `Sync Blueprint`를 실행합니다.
4. PostgreSQL 데이터베이스 생성 여부를 확인합니다.
5. 웹서비스 Events에서 재배포 완료를 확인합니다.

## 로컬 실행

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

로컬에서는 `DATABASE_URL`이 없으면 SQLite 파일을 사용합니다.
Render에서는 PostgreSQL만 사용합니다.

## 무료 요금제 주의

Render 무료 PostgreSQL은 시험용이며 일정 기간 후 만료될 수 있습니다.
실제 운영 전에는 유료 데이터베이스 또는 별도 장기 저장소로 전환해야 합니다.
