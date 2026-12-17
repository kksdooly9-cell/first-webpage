# 강관식 포트폴리오 - 미션 1

HTML, CSS, JavaScript만으로 만든 반응형 자기소개 웹사이트입니다. 정규과정 AI/SW 기초의 '나를 소개하는 웹페이지 처음부터 만들기' 미션을 수행하기 위해 작성했습니다. React, Vue, Bootstrap 등 외부 프레임워크는 사용하지 않았습니다.

## 제출 정보

- 이름: 강관식
- GitHub ID: `kksdooly9-cell`
- 제출 대상 저장소: [kksdooly9-cell/first-webpage](https://github.com/kksdooly9-cell/first-webpage)
- GitHub Pages 예정 주소: https://kksdooly9-cell.github.io/first-webpage/
- 배포 상태: GitHub main 브랜치 업로드 확인됨. GitHub Pages 공개 배포 여부는 별도 확인 필요합니다.
- 로컬 폴더: `C:\Users\kang\first1` (한글 탐색기에서 C:\사용자\kang\first1)

## 1. 프로젝트 구조

```text
first1/
├── index.html                  # HTML: 내용 및 구조
├── css/
│   └── style.css               # CSS: 스타일, 레이아웃, 반응형
├── js/
│   └── main.js                 # JavaScript: 동작, API, 폼
├── images/
│   ├── profile.jpg             # 자기소개용 이니셜 아바타
│   ├── screenshot-desktop.jpg  # 실제 데스크톱 화면
│   ├── screenshot-mobile.jpg   # 실제 모바일 폭 검증 화면
│   ├── screenshot-dark.jpg     # 다크 모드 화면
│   ├── screenshot-mobile-menu.jpg
│   └── screenshot-api-test.jpg # 모의 API 검증 화면
├── logs/
│   ├── work-log.md             # 실제 수행 작업 기록
│   └── test-results.md         # 브라우저 검증 결과
├── tests/
│   └── check_mission.py        # 선택 자동화 테스트(사이트 실행에는 불필요)
├── .vscode/
│   └── extensions.json         # Live Server 추천
├── .nojekyll                   # 정적 GitHub Pages 지원
└── README.md
```

## 2. 실행 방법 (Windows / VS Code)

1. ZIP의 압축을 풀어 `C:\Users\kang\first1` 폴더에 위 구조대로 저장합니다.
2. VS Code를 실행한 뒤 **파일 → 폴더 열기**에서 `C:\Users\kang\first1`을 선택합니다.
3. 왼쪽 확장(Extensions) 아이콘을 누르고 Live Server를 검색하여 설치합니다.
4. 탐색기에서 `index.html`에 마우스 오른쪽 버튼을 클릭한 후 **Open with Live Server**를 누릅니다.
5. Chrome에서 열리는 주소(보통 http://127.0.0.1:5500/)를 확인합니다.
6. F12 → Console / Elements / Network에서 동작을 확인합니다. Ctrl+S로 수정 내용을 저장하면 Live Server가 브라우저를 새로고침합니다.

사이트 실행에는 Node.js, Python, npm 설치가 필요하지 않습니다. GitHub API 연동은 인터넷 연결이 필요합니다. Python 테스트는 선택이며 웹사이트 사용과 무관합니다.

## 3. 사용 기술

| 분류 | 적용 기술 |
|---|---|
| HTML5 | 시맨틱 태그, 앵커 링크, 이미지 alt, label-for/id |
| CSS3 | :root 변수, 다크 모드, Flexbox, Grid, 미디어 쿼리, hover, transition, box-shadow |
| JavaScript ES6+ | const/let, 화살표 함수, 구조분해 할당, 템플릿 리터럴, map/filter/forEach |
| DOM / 이벤트 | querySelector/All, addEventListener, textContent, innerHTML, classList |
| 비동기 처리 | fetch, async/await, try/catch, response.ok |
| 상태 저장 | localStorage, data-theme |
| 스크롤 애니메이션 | IntersectionObserver |
| 배포 | Git / GitHub 업로드 완료 / GitHub Pages 공개 배포 확인 전 |

## 4. 미션 요구사항 체크리스트

| 요구사항 | 구현 위치 및 결과 |
|---|---|
| 파일 구조 분리 | index.html, css/style.css, js/main.js, images/ |
| 6개 영역 | Hero, About, Skills, Projects, Contact, Footer |
| 시맨틱 마크업 | header, nav, main, section, article(API 카드), footer |
| 메뉴 앵커 링크 | href="#hero", "#about", "#skills", "#projects", "#contact" |
| 이미지 alt, label 연결 | profile.jpg의 의미 있는 alt, 이름/이메일/메시지 for-id |
| CSS 변수 및 다크 변수 | :root, [data-theme="dark"] |
| 레이아웃 | nav는 Flexbox, Projects는 auto-fit/minmax Grid |
| 모바일 퍼스트 | 768px(태블릿), 1024px(데스크톱) 미디어 쿼리 |
| hover, transition, 그림자 | .btn, .card |
| defer, 외부 JS | index.html의 script defer, 인라인 이벤트/스타일 없음 |
| 햄버거 메뉴 | classList.toggle('active'), 링크 클릭 시 자동 닫힘 |
| 부드러운 스크롤 | scrollIntoView, scrollTo |
| 헤더 및 맨 위 버튼 | scroll 이벤트 + classList.toggle |
| 다크 모드 상태 유지 | localStorage.getItem/setItem 및 renderTheme |
| 스크롤 애니메이션 | IntersectionObserver, classList.add('show') |
| 문의 폼 검사 | 빈 필드, 이메일 정규식, 오류 및 성공 메시지 |
| GitHub API | 본인 ID 공개 저장소, 포크 제외, 로딩/성공/오류/빈 상태, 재시도 |
| 상태 패턴 3개 이상 | 테마, API, 폼, 언어 필터 |
| README 및 증빙 | 이 파일 및 images/와 logs/ |
| GitHub Pages | GitHub 저장소 업로드 완료, Pages 공개 배포 및 기능 확인 필요 |

## 5. 기준값

| 항목 | 기준 |
|---|---|
| 헤더 배경 변경 | 스크롤 60px 이상 |
| 맨 위 버튼 표시 | 스크롤 300px 이상 |
| 스크롤 애니메이션 | IntersectionObserver threshold 0.2 |
| 태블릿 | 768px 이상 |
| 데스크톱 | 1024px 이상 |
| 저장소 API | https://api.github.com/users/kksdooly9-cell/repos |
| API 정렬 | 최근 업데이트순, 최대 100개/페이지, 다음 페이지 있으면 이어서 요청 |
| 테마 저장 키 | theme |

## 6. 핵심 동작 원리

```text
사용자 이벤트 → 상태 변경 → DOM 업데이트
```

- 테마: 버튼 클릭 → theme 값 변경 → localStorage 저장 → renderTheme() 호출 → html의 data-theme 속성과 버튼 글자 변경.
- GitHub: 페이지 열기/다시 시도 → setProjectState({status: 'loading'}) → fetch/await → success/error/empty 상태 확정 → renderProjects() 호출 → 카드 또는 안내 표시.
- 폼: 입력/제출 → checkField()가 검사 결과 계산 → classList 및 textContent로 오류 표시/숨김 → 모든 필드 통과 시 성공 문구 표시.
- 필터(보너스): 사용 언어 변경 → filter 상태 변경 → filter()+map() → 해당 카드 목록 다시 렌더링.
- 시스템 다크 모드(보너스): 저장된 값이 없으면 prefers-color-scheme 확인.

## 7. 스크린샷

아래 이미지는 2026-12-17 로컬 테스트 당시 촬영한 화면입니다. 당시 GitHub 공개 API는 빈 배열을 반환했지만, 현재 저장소 상황을 의미하지는 않습니다. 카드 성공 화면은 모의 응답을 사용한 테스트로 실제 저장소 목록이 아닙니다.

### 데스크톱 (라이트 모드)
![데스크톱 화면](images/screenshot-desktop.jpg)

### 모바일 (390px 프레임, 스크롤바 제외 내용폭 375px)
![모바일 화면](images/screenshot-mobile.jpg)

### 모바일 햄버거 메뉴
![모바일 메뉴](images/screenshot-mobile-menu.jpg)

### 다크 모드
![다크 화면](images/screenshot-dark.jpg)

### API 성공 응답 테스트
아래 스크린샷은 가상의 저장소 목록을 이용한 테스트입니다. 실제 계정의 프로젝트 목록으로 오인하지 마세요.
![API 테스트 카드](images/screenshot-api-test.jpg)

## 8. API 확인 및 문제 해결

- 정상적인 공개 저장소가 있으면 카드에 이름, 설명, 언어, 별 개수, GitHub 링크가 표시됩니다.
- 빈 배열 또는 포크를 제외하고 표시할 저장소가 없으면 '표시할 프로젝트가 없습니다.'라고 표시합니다.
- 인터넷 또는 요청 제한으로 실패하면 오류 문구와 '다시 시도'가 표시됩니다.

- 비인증 API의 기본 요청 제한은 시간당 60회입니다. 반복 새로고침을 피하고 HTTP 403/429가 발생하면 요청 제한 및 네트워크를 확인하세요.
- CSS/JS가 적용되지 않으면 Network 탭으로 파일의 404 여부를 확인하세요. 경로 대소문자도 일치해야 합니다.
- 개인 인증 토큰 및 비밀번호는 HTML, JS, README에 기록하지 않습니다.

## 9. GitHub 제출 및 Pages 배포

### GitHub 웹에서 올리기 (초보자 권장)

1. https://github.com 에서 `kksdooly9-cell` 계정으로 로그인합니다.
2. `first-webpage` 저장소를 엽니다. 없다면 사용자 계정으로 생성합니다. 무료 GitHub Pages를 공개 배포하려면 공개 저장소가 필요할 수 있으므로 공개 범위를 직접 확인합니다.
3. 저장소에 기존 파일이 있으면 먼저 백업하고, **Add file → Upload files**에서 first1 폴더 자체가 아니라 그 안의 파일과 폴더를 올립니다.
4. 기존 같은 이름의 파일과 충돌하면 바로 덮어쓰지 말고 기존 README/index.html 등 보존 여부를 결정합니다.
5. 저장소 루트에 index.html이 있는지 확인하고 Commit changes를 누릅니다.
6. Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main(실제 기본 브랜치명 확인) → / (root) → Save.
7. 배포가 끝나면 Settings → Pages의 실제 URL을 열고 화면과 모든 기능이 동작하는지 확인합니다.
8. 배포 주소와 상태를 이 README에서 실제 확인값으로 고친 뒤 커밋합니다.

저장소에 이미 파일이 있다면 기존 이력을 지우는 `git push --force`는 사용하지 마세요.

## 10. 과제 발표에서 설명할 질문과 답변

1. **왜 시맨틱 태그를 사용했나요?** header, nav, main, section, article, footer로 역할을 구분하면 브라우저·검색엔진·보조기술과 개발자가 내용의 구조를 이해하기 쉽습니다.
2. **Flexbox와 Grid의 차이는?** Flexbox는 한 축을 중심으로 정렬하기에 적합해 메뉴에 사용했습니다. Grid는 행과 열을 동시에 배치하기에 적합해 프로젝트 카드에 사용했습니다.
3. **DOM과 이벤트는?** querySelector로 화면 요소를 찾고 addEventListener로 클릭, 입력, 제출, 스크롤 이벤트를 연결했습니다. 발생 시 classList 및 textContent 등으로 표시를 바꿉니다.
4. **ES6+ 문법은 어디에?** 화살표 함수로 처리 함수를 작성하고 구조분해로 저장소 이름/설명/언어를 꺼냈습니다. map은 카드 HTML 생성, filter는 포크 제외 및 언어 필터, forEach는 이벤트 등록 및 애니메이션에 사용했습니다.
5. **fetch의 상태 처리 방법은?** 요청 전 로딩, 응답이 성공한 경우 카드 또는 빈 상태, HTTP 오류나 예외가 발생한 경우 오류+재시도 화면을 보여줍니다.
6. **이벤트→상태→화면 업데이트 예시는?** 다크 모드 버튼 클릭으로 theme 값을 변경하고 localStorage에 저장한 뒤 data-theme과 버튼 글자를 갱신합니다.

## 11. 수정 시 유의사항

- 안내서에 이름 외 개인 정보와 실사진/실제 이메일이 제공되지 않아 K 이니셜 아바타와 예시 이메일을 사용했습니다. 실제 공개할 프로필 이미지와 이메일이 있다면 profile.jpg와 footer 링크를 변경하세요.
- 문의 폼은 유효성 검증과 성공 문구 실습입니다. 이메일을 실제 전송하는 보너스 과제는 개인정보 및 외부 서비스 계정이 필요해 구현하지 않았습니다.
- GitHub에 공개되면 페이지의 이름과 프로필이 다른 사용자에게 보일 수 있으므로 내용을 검토하세요.
- 본 프로젝트는 안내서의 UI 흐름을 충실하게 구현하고, 색상/배치 및 일부 설명 문구는 가독성을 위해 독자적으로 구성했습니다.
- 실제 배포가 끝나면 GitHub Pages 주소에서 데스크톱/모바일/다크 모드 및 API를 다시 검증하여 최종 스크린샷을 교체하세요.
