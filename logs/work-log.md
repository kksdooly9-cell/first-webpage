# 작업 과정 기록
작업일: 2026-12-17

## 1. 요구사항 분석
- HWP Section0 본문과 미리보기 텍스트를 추출하여 전체 기능 요구사항 확인.
- PDF 안내서 22쪽을 읽고 HTML/CSS/JS 구조, 기준값, README 및 배포 조건 확인.
- 제공된 자기소개 예시의 이름과 문구, GitHub ID를 반영.

## 2. 실제 작업
1. first1/css, js, images, logs, tests 폴더 생성.
2. index.html, css/style.css, js/main.js 작성.
3. profile.jpg 생성 (실제 사진 대신 이니셜 아바타).
4. JavaScript 문법 검사: `node --check first1/js/main.js` 정상 종료(0).
5. 로컬 HTTP 미리보기에서 실제 Chrome 브라우저로 기능 확인.
6. 실제 공개 GitHub API 요청 결과 HTTP 200 및 빈 배열 [] 확인.
7. 데스크톱·모바일·다크모드·API 모의 테스트 화면 촬영.
8. README 작성, 기능 검증 결과 정리, ZIP 패키징.

## 3. 문제 해결 기록
- 로컬 Chromium 자동 테스트가 실행 파일 부재 오류로 시작되지 않아, 제공된 Chrome 브라우저 미리보기에서 수동 기능 검증을 수행함.
- 공개 GitHub API 목록이 비어 있는 상태를 장애로 오인하지 않고 빈 상태 UI를 확인. 별도의 HTTP 403/성공 모의 테스트로 나머지 화면을 검증함.
- GitHub 연결이 재인증 필요 상태여서 저장소에 쓰지 못함. 비로그인 브라우저에서도 대상 저장소 URL은 404였음. 비공개 저장소인지 미생성 상태인지 로그인 전에는 판단할 수 없음.

## 4. 아직 필요한 작업
- 사용자 PC의 C:\Users\kang\first1에 압축 풀기.
- 사용자 GitHub 인증을 완료하고 지정 저장소에 업로드.
- Pages 배포 후 실제 URL 및 모든 기능 최종 확인.
