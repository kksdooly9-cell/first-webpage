
# 강관식 포트폴리오 - 미션 1

HTML, CSS, JavaScript를 활용하여 제작한 반응형 자기소개 웹사이트임.

정규과정 AI/SW 기초의 '나를 소개하는 웹페이지 처음부터 만들기' 미션을 수행하기 위해 제작함.

React, Vue, Bootstrap 등 외부 프레임워크 및 UI 라이브러리는 사용하지 않음.


## 배포 URL

https://kksdooly9-cell.github.io/first-webpage/

## 실행 방법

1. 저장소 Clone
   `git clone https://github.com/kksdooly9-cell/first-webpage.git`
2. VS Code로 프로젝트 열기
3. Live Server 확장 프로그램 설치
4. index.html에서 Open with Live Server 실행

## 1. 개발 환경
  - HTML5
  - CSS3
  - JavaScript ES6+
  - GitHub REST API
  - GitHub Pages
  - VS Code
  - Live Server
외부 프레임워크 및 UI 라이브러리는 사용하지 않음.

## 2. 프로젝트 구조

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
│   ├── screenshot-api-test.jpg # 모의 API 검증 화면
│   ├── breakpoint-390-verified.jpg  # 평가 보완: 모바일
│   ├── breakpoint-768-verified.jpg  # 평가 보완: 태블릿
│   ├── breakpoint-1024-verified.jpg # 평가 보완: 데스크톱
│   ├── storage-blocked-dark.jpg / storage-blocked-reload.jpg
│   ├── api-success-live.jpg
│   └── form-success-final.jpg / form-errors-final.jpg
├── logs/
│   ├── review-verification.md  # 평가 보완 실측·실제 배포 검증
│   ├── work-log.md             # 실제 수행 작업 기록
│   └── test-results.md         # 브라우저 검증 결과
├── tests/
│   ├── check_mission.py        # 선택 Playwright 자동 테스트
│   ├── responsive-preview.html # 브레이크포인트 비교 및 저장소 차단 실습
│   ├── responsive-preview.css  # 검증 페이지 전용 CSS
│   └── responsive-preview.js   # 폭 측정 및 sandbox 설정
├── .vscode/
│   └── extensions.json         # Live Server 추천
├── .nojekyll                   # 정적 GitHub Pages 지원
├── main.js / style.css         # 이전 업로드 호환 복사본; 원본과 동일
├── check_mission.py            # tests/check_mission.py 실행용 진입점
├── extensions.json             # 이전 호환 복사본
└── README.md
```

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
| 배포 | Git / GitHub 업로드 완료 / GitHub Pages 실제 주소 접속 확인 |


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
| README 및 증빙 | 이 파일 및 images/와 logs/review-verification.md |
| GitHub Pages | GitHub 저장소 main 및 실제 Pages 주소 확인; 최신 검증 결과는 logs/ 참조 |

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

## 6. 상호작용과 핵심 상태 흐름

```text
사용자 이벤트 → 상태 변경 → DOM 업데이트
```

### 6-1. 메뉴, 스크롤, 헤더 및 애니메이션

| 사용자 행동 / 조건 | 상태 변경·핵심 함수 | 결과 화면 및 검증 방법 |
|---|---|---|
| 모바일 햄버거 클릭 | `classList.toggle('active')`, `updateMenuButton` | 세로 메뉴 열림/닫힘, `aria-expanded` 갱신 |
| 메뉴 링크 클릭 또는 Esc | `closeMenu`, `scrollIntoView` | 링크 섹션으로 부드럽게 이동, 모바일 메뉴 자동 닫힘; Esc는 버튼 포커스 복귀 |
| 768px 경계 넘김 | `matchMedia`의 change 이벤트, `closeMenu` | 화면 너비 변경 후 이전 모바일 열린 상태 제거 |
| 스크롤 60px 이상 | `updateScroll` → `.header.scrolled` | 고정 헤더에 배경·그림자 표시, 상단 복귀 시 제거 |
| 스크롤 300px 이상 | `updateScroll` → `.scroll-top.show` | 맨 위로 버튼 표시; 클릭하면 `scrollTo({top: 0})`, 300px 미만에서 숨김 |
| 섹션이 화면에 진입 | `IntersectionObserver`의 threshold 0.2, `classList.add('show')`, `unobserve` | About 등 콘텐츠가 한 번 부드럽게 나타남 |

`prefers-reduced-motion: reduce` 환경에서는 이동 애니메이션 및 등장 효과를 줄여 콘텐츠를 바로 읽을 수 있습니다.

### 6-2. 다크 모드

- 버튼 클릭 → `theme` 변경 → `localStorage.setItem('theme', theme)` → `renderTheme()` → `<html data-theme>` 및 버튼 문구·`aria-pressed` 갱신.
- 페이지 재실행: `readTheme()`에서 저장된 light/dark를 불러오고, 저장값이 없으면 `prefers-color-scheme`으로 초기값을 정합니다.
- **저장소가 차단되면 현재 페이지에서 테마 전환은 가능하지만 새로고침 후에는 유지되지 않고 시스템 기본 테마로 시작합니다.**
- 비교 도구의 `localStorage 차단 실습` 옵션은 sandbox로 실제 접근 차단 환경을 만듭니다. 다크 모드 클릭 → 프레임 새로고침 → 시스템 기본 테마 복귀를 확인할 수 있습니다.

### 6-3. GitHub API 및 언어 필터

페이지 열기/재시도 → `setProjectState({status: 'loading'})` → `fetch/await` → `response.ok` 확인, 포크 제외, 다음 페이지 취합 → `success/error/empty` → `renderProjects()`.

| 상태 | 표시 | 확인 방법 |
|---|---|---|
| loading | 스피너 및 로딩 글자 | F12 Network를 느리게 설정 후 새로고침 |
| success | 저장소 이름, 설명, 언어, 별 수, 링크 | 온라인 상태에서 실제 공개 저장소 확인 |
| error | 오류 안내 및 다시 시도 버튼 | F12 Network → Offline 후 새로고침; Online 복구 후 재시도 |
| empty | 표시할 프로젝트 없음 안내 | 자동 테스트의 빈 배열 모의 응답 |

보너스 언어 필터: 사용 언어 선택 → `filter` 상태 변경 → `filter()+map()` → 해당 카드 목록 다시 렌더링. 실제 프로젝트 데이터는 GitHub 공개 API에서만 가져옵니다. 모의 데이터는 테스트 코드에만 있습니다.

### 6-4. 문의 폼

입력/제출 → `checkField()`로 필수 입력 및 이메일 형식 검사 → `classList`·`textContent`로 오류 갱신 → 정상 입력 시 성공 문구 및 폼 초기화. 첫 번째 잘못된 입력 칸에 포커스를 이동한다. 연속 제출 시 이전 성공 안내가 남지 않게 초기화하도록 개선함.

## 7. 스크린샷 및 검증 증빙

### 평가 보완: 최신 브레이크포인트 비교 (실제 Pages)

390px, 768px, 1024px의 별도 브라우저 캡처입니다. 측정 패널의 프레임 폭과 문서폭, 적용된 메뉴와 Hero 방향을 확인할 수 있습니다.

**모바일 390px** — 세로 배치, 햄버거 메뉴

![모바일 390px 실제 비교](images/breakpoint-390-verified.jpg)

**태블릿 768px** — 가로 배치, 일반 메뉴. 태블릿 제목 줄바꿈 개선. (미리보기에서 마지막 음절이 단독 줄로 표시되지 않도록 보완)

![태블릿 768px 실제 비교](images/breakpoint-768-verified.jpg)

**데스크톱 1024px** — 가로 배치, Hero 간격 70px

![데스크톱 1024px 실제 비교](images/breakpoint-1024-verified.jpg)

320~1440px 7개 폭의 실측 표와 실제 기능 검증 결과는 [logs/review-verification.md](logs/review-verification.md)에서 확인할 수 있습니다.

### 평가 보완: 다크 모드 저장소 차단, API, 폼

| 실제 검증 | 증빙 |
|---|---|
| 저장소 차단 상태의 테마 전환 / 새로고침 후 기본 테마 | [전환](images/storage-blocked-dark.jpg) / [새로고침](images/storage-blocked-reload.jpg) |
| GitHub Pages 실제 API 성공 | [실제 first-webpage 카드](images/api-success-live.jpg) |
| 정상 폼 제출 / 빈 폼 재제출 오류 | [폼 성공](images/form-success-final.jpg) / [빈 폼 오류](images/form-errors-final.jpg) |

### 기존 검증 기록 (역사적 증빙)

아래 이미지는 2026-12-17 로컬 테스트 당시 촬영한 화면입니다. 당시 GitHub 공개 API는 빈 배열을 반환했지만, 현재 저장소 상황을 의미하지는 않습니다. 카드 성공 화면은 모의 응답을 사용한 테스트로 실제 저장소 목록이 아닙니다.

### 이전 검증 이미지: 데스크톱 (라이트 모드)
![데스크톱 화면](images/screenshot-desktop.jpg)

### 이전 검증 이미지: 모바일 (390px 프레임, 스크롤바 제외 내용폭 375px)
![모바일 화면](images/screenshot-mobile.jpg)

### 모바일 햄버거 메뉴
![모바일 메뉴](images/screenshot-mobile-menu.jpg)

### 다크 모드
![다크 화면](images/screenshot-dark.jpg)

### API 성공 응답 테스트
아래 스크린샷은 가상의 저장소 목록을 이용한 테스트입니다. 실제 계정의 프로젝트 목록으로 오인하지 마세요.
![API 테스트 카드](images/screenshot-api-test.jpg)

### 검증 재현 방법

Windows에서 선택 자동 테스트를 실행할 경우 (웹사이트 본체 실행에는 필요 없음):

```powershell
python -m pip install playwright
python -m playwright install chromium
python tests/check_mission.py
```

로컬 자동 테스트는 GitHub API 응답만 모의 처리합니다. 브라우저 설치가 필요합니다. 이번 작업 환경에서는 Chromium 실행 파일이 없어 자동 테스트를 완료하지 못했으며, 실제 Pages를 별도로 검증했습니다. 자동 테스트 실행이 모두 성공하면 결과는 `logs/automated-test-results.md`에 자동 기록됩니다. 실제 Pages 검증과 모의 테스트를 구분합니다.

## 8. API 확인 및 문제 해결

- 정상적인 공개 저장소가 있으면 카드에 이름, 설명, 언어, 별 개수, GitHub 링크가 표시된다.
- 빈 배열 또는 포크를 제외하고 표시할 저장소가 없으면 '표시할 프로젝트가 없습니다.'라고 표시한다.
- 인터넷 또는 요청 제한으로 실패하면 오류 문구와 '다시 시도'가 표시된다.

- 비인증 API의 기본 요청 제한은 시간당 60회입니다. 반복 새로고침을 피하고 HTTP 403/429가 발생하면 요청 제한 및 네트워크를 확인해야 함.
- CSS/JS가 적용되지 않으면 Network 탭으로 파일의 404 여부를 확인하세요. 경로 대소문자도 일치해야 함.
- 개인 인증 토큰 및 비밀번호는 HTML, JS, README에 기록하지 않는다.

### 기존 first1 폴더에서 최신 보완 내용 받기 (PowerShell)

```powershell
cd C:\Users\kang\first1
git remote -v
git status
git pull --ff-only origin main
git status
git log -1 --oneline
```

`origin`이 `https://github.com/kksdooly9-cell/first-webpage.git`인지 확인. 수정 중이거나 충돌 가능성이 있는 파일이 있으면 먼저 보존하고 `git pull`을 중단한다. `--force`나 `reset --hard`로 기존 파일을 지우지 않는다.

## 9. 학습 내용

- 시맨틱 HTML 구조 설계
- CSS Flexbox 및 Grid
- 반응형 웹 디자인
- DOM 선택 및 조작
- 이벤트 처리
- ES6+ 문법
- 배열 메서드
- 비동기 처리
- REST API 연동
- 이벤트 → 상태 변경 → 화면 렌더링
