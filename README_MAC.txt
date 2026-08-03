맥에서 사용하는 방법

1. 이 ZIP 파일을 압축 해제합니다.
2. 압축을 푼 폴더 안에 app 폴더가 그대로 있는지 확인합니다.
3. GitHub Desktop을 열고 jogyeongmaru-report 저장소를 Clone 합니다.
4. 이 폴더 안의 모든 파일과 app 폴더를 Clone한 저장소 폴더에 복사합니다.
5. GitHub Desktop에서 Commit to main → Push origin을 누릅니다.

로컬 실행
- start_local.command를 우클릭 → 열기
- 보안 경고가 나오면 다시 열기
- 브라우저에서 http://127.0.0.1:8000 접속

터미널에서 실행 권한이 필요하면:
chmod +x start_local.command
chmod +x push_to_github.command

직접 GitHub 업로드
- push_to_github.command는 터미널용입니다.
- GitHub 인증 상태에 따라 로그인 창이 뜰 수 있습니다.
