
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

## 햄버거 메뉴바 이용 방법 (2026-12-19 개선)

- 모바일뿐 아니라 태블릿·PC에서도 오른쪽 상단의 세 줄 메뉴 버튼(☰)을 누르면 홈·소개·기술·프로젝트·연락하기 메뉴가 열린다.
- 열리면 버튼이 X 모양으로 바뀌며, 다시 누르거나 메뉴 선택, 바깥 클릭, Esc 키로 닫힌다.
- 768px 이상은 기존 가로 빠른 이동 메뉴도 유지한다. 768px 미만은 햄버거 메뉴만 표시한다.
- 키보드로 메뉴를 열면 첫 링크에 포커스가 이동하고 Esc를 누르면 버튼으로 돌아온다. 메뉴 링크를 누르면 해당 섹션까지 부드럽게 이동한다.
- 다크 모드에서도 같은 색상 변수로 표시되며, 화면 높이가 낮으면 메뉴 내부를 스크롤할 수 있다.

확인: [실제 배포 사이트](https://kksdooly9-cell.github.io/first-webpage/) · [반응형 비교 도구](https://kksdooly9-cell.github.io/first-webpage/tests/responsive-preview.html)

## 보너스 과제 (2026-12-19 추가)

첨부된 「미션1 보너스 과제」의 4개 항목을 반영했습니다.

| 과제 | 구현 내용 | 완료 상태 |
|---|---|---|
| 1. 프로젝트 필터링 | GitHub 언어별 버튼 자동 생성, `array.filter()`와 `map()`, 선택 버튼 `aria-pressed` 표시, 전체 복귀 | 구현 완료 |
| 2. 타이핑 효과 | Hero 소개 문장 한 글자씩 65ms 간격 표시, 완료 후 원문 유지, 모션 감소 설정 존중 | 구현 완료 |
| 3. 폼 실제 전송 | Formspree POST 연동, 입력 검사·전송 중 중복 방지·성공/실패 처리 | 구현 및 실제 이메일 수신 검증 완료 (PASS) |
| 4. 시스템 다크 모드 감지 | `matchMedia('(prefers-color-scheme: dark)')` 초기/변경 감지, 수동 선택 우선 | 구현 완료 |

### Formspree 수신 주소 발급 및 연결 (보너스 3번)

1. [Formspree 가입](https://formspree.io/register) 후 이메일 주소를 인증합니다.
2. 대시보드의 **+ → New Form**에서 폼을 생성하고 수신 메일 설정을 확인합니다.
3. 생성한 폼의 **Integration** 탭에서 `https://formspree.io/f/실제발급ID` 형태의 Endpoint를 복사합니다.
4. `index.html`의 문의 폼에 있는 `data-endpoint`에 해당 **공개 폼 URL**을 입력합니다. 비밀번호나 API 비밀 키를 저장소에 넣지 않습니다.
5. 수정 후 GitHub에 반영하고, 웹페이지에서 본인의 테스트 이름·회신 이메일·메시지를 입력해 발송합니다. Formspree 서버 접수와 실제 수신함 도착을 확인합니다.

2026-12-19 사용자에게 발급받은 공개 폼 URL `https://formspree.io/f/xoewnrnv`을 `index.html`의 `data-endpoint`에 설정했습니다. 실제 배포 페이지에서 테스트 메시지를 발송해 Formspree 서버의 정상 접수 및 폼 초기화를 확인했고, 사용자가 이메일이 정상 도착했음을 확인했습니다. 미설정인 경우 외부 요청을 보내지 않으며 실제 전송 성공을 표시하지 않습니다. 성공·실패·중복 제출은 별도의 모의 응답으로 검증합니다. 설정된 경우에만 입력한 이름·이메일·메시지가 Formspree로 전송된다는 사실을 폼에 표시합니다.

공식 안내: [Formspree HTML Form](https://help.formspree.io/articles/building-your-form/building-an-html-form/).

### 보너스 과제 검증 재현

Node.js가 있으면 `node tests/check_bonus.js`를 실행합니다(외부 요청 없음). 브라우저 자동 검증은 7절 참조. 최신 검증 기록은 [작업 로그](logs/work-log.md)에 남깁니다.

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
│   ├── check_bonus.js          # Node.js 보너스 모의 테스트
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
| 햄버거 메뉴 | 모바일·태블릿·PC 공통, classList.toggle('active'), X 아이콘, 링크·바깥 클릭·Esc로 닫힘 |
| 부드러운 스크롤 | scrollIntoView, scrollTo |
| 헤더 및 맨 위 버튼 | scroll 이벤트 + classList.toggle |
| 다크 모드 상태 유지 | localStorage.getItem/setItem, matchMedia 시스템 변화, renderTheme |
| 스크롤 애니메이션 | IntersectionObserver, classList.add('show') |
| 문의 폼 검사 | 빈 필드, 이메일 정규식, Formspree 설정/전송 상태, 오류 및 접수 메시지 |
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
| 타이핑 속도 | 65ms/글자 |
| 이메일 전송 응답 대기 | 15초 |

## 6. 상호작용과 핵심 상태 흐름

```text
사용자 이벤트 → 상태 변경 → DOM 업데이트
```

### 6-1. 메뉴, 스크롤, 헤더 및 애니메이션

| 사용자 행동 / 조건 | 상태 변경·핵심 함수 | 결과 화면 및 검증 방법 |
|---|---|---|
| 모든 화면에서 햄버거 클릭 | `classList.toggle('active')`, `updateMenuButton` | 세로 메뉴 열림/닫힘, X 전환 및 `aria-expanded` 갱신 |
| 메뉴 링크 클릭 또는 Esc | `closeMenu`, `scrollIntoView` | 링크 섹션으로 부드럽게 이동, 모바일 메뉴 자동 닫힘; Esc는 버튼 포커스 복귀 |
| 768px 경계 넘김 | `matchMedia`의 change 이벤트, `closeMenu` | 화면 너비 변경 후 열린 메뉴 상태 제거 |
| 스크롤 60px 이상 | `updateScroll` → `.header.scrolled` | 고정 헤더에 배경·그림자 표시, 상단 복귀 시 제거 |
| 스크롤 300px 이상 | `updateScroll` → `.scroll-top.show` | 맨 위로 버튼 표시; 클릭하면 `scrollTo({top: 0})`, 300px 미만에서 숨김 |
| 섹션이 화면에 진입 | `IntersectionObserver`의 threshold 0.2, `classList.add('show')`, `unobserve` | About 등 콘텐츠가 한 번 부드럽게 나타남 |

`prefers-reduced-motion: reduce` 환경에서는 이동 애니메이션 및 등장 효과를 줄여 콘텐츠를 바로 읽을 수 있습니다.

### 6-2. 다크 모드

- 버튼 클릭 → `theme` 변경 → `localStorage.setItem('theme', theme)` → `renderTheme()` → `<html data-theme>` 및 버튼 문구·`aria-pressed` 갱신.
- 페이지 재실행: `readThemePreference()`에서 저장된 light/dark를 불러오고, 저장값이 없으면 `prefers-color-scheme`으로 초기값을 정하고 시스템 설정 변경 이벤트도 반영합니다. 직접 테마 버튼을 사용하면 해당 선택이 우선합니다.
- **저장소가 차단되면 현재 페이지에서 테마 전환은 가능하지만 새로고침 후에는 유지되지 않고 시스템 기본 테마로 시작합니다.**
- 비교 도구의 `localStorage 차단 실습` 옵션은 sandbox로 실제 접근 차단 환경을 만듭니다. 다크 모드 클릭 → 프레임 새로고침 → 시스템 기본 테마 복귀를 확인할 수 있습니다.

### 6-3. GitHub API 및 언어 필터

페이지 열기/재시도 → `setProjectState({status: 'loading'})` → `fetch/await` → `response.ok` 확인, filter()로 포크·이름 없는 항목 제외, map()으로 카드용 필드 5개 변환, 다음 페이지 취합 → `success/error/empty` → `renderProjects()`.

| 상태 | 표시 | 확인 방법 |
|---|---|---|
| loading | 스피너 및 로딩 글자 | F12 Network를 느리게 설정 후 새로고침 |
| success | 저장소 이름, 설명, 언어, 별 수, 링크 | 온라인 상태에서 실제 공개 저장소 확인 |
| error | 오류 안내 및 다시 시도 버튼 | F12 Network → Offline 후 새로고침; Online 복구 후 재시도 |
| empty | 표시할 프로젝트 없음 안내 | 자동 테스트의 빈 배열 모의 응답 |

**API 응답 가공 (filter → map):** `fetchProjects()`의 각 페이지에서 배열 메서드를 연결하여 필요한 저장소와 필드만 가져옵니다.

```javascript
const projects = data
  .filter((repo) => repo && !repo.fork &&
    typeof repo.name === 'string' && repo.name.trim() !== '')
  .map((repo) => ({
    name: repo.name,
    description: repo.description || '아직 설명이 없어요.',
    language: repo.language || '기타',
    html_url: repo.html_url,
    stargazers_count: repo.stargazers_count ?? 0
  }));
repos.push(...projects);
```

- `filter()`: 조건에 맞는 저장소만 남겨 새로운 배열을 만듭니다. 포크 및 이름 없는 항목을 제외합니다.
- `map()`: 남은 각 저장소를 이름·설명·언어·링크·별 수로 구성된 새 객체로 변환하고, 설명·언어·별 수가 없을 경우 기본값을 적용합니다.
- 원본 응답은 변경하지 않으며, 다음 페이지까지 동일하게 가공한 뒤 상태에 저장합니다.

언어 필터: `updateLanguageOptions()`가 API 언어별 버튼을 생성하며 선택 버튼의 `aria-pressed`를 갱신합니다. 버튼 클릭 → `filter` 상태 변경 → `filter()+map()` → 해당 카드 목록 다시 렌더링. 실제 프로젝트 데이터는 GitHub 공개 API에서만 가져옵니다. 모의 데이터는 테스트 코드에만 있습니다.

### 6-4. 문의 폼

입력/제출 → `checkField()`로 필수 입력 및 이메일 형식 검사 → 오류 갱신 및 첫 오류 필드 포커스 → 설정된 Formspree URL 확인 → `fetch()` POST 및 `FormData` 전송 → 서버 성공 응답 시 접수 안내·폼 초기화. 실패 시 입력을 보존하고 재시도 가능. 전송 중 버튼 비활성화, 15초 타임아웃, 중복 방지. 미설정 시 실제 발송하지 않고 설정 필요 안내.

## 7. 스크린샷 및 검증 증빙

다음 스크린샷은 이전 평가 보완 시 촬영한 증빙이며 보너스 버전의 새 버튼·실제 이메일 수신을 입증하지 않습니다.

### 평가 보완: 최신 브레이크포인트 비교 (실제 Pages)

아래는 2026-12-17 당시 390px, 768px, 1024px의 별도 브라우저 캡처입니다. 2026-12-19 개선 후에는 모든 화면에 햄버거 메뉴 버튼도 표시됩니다. 측정 패널의 프레임 폭과 문서폭, 적용된 메뉴와 Hero 방향을 확인할 수 있습니다.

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

로컬 자동 테스트는 GitHub API와 Formspree 응답을 모의 처리하며 실제 이메일을 발송하지 않습니다. 브라우저 설치가 필요합니다. 이번 작업 환경에서는 Chromium 실행 파일이 없어 자동 테스트를 완료하지 못했으며, 실제 Pages를 별도로 검증했습니다. 자동 테스트 실행이 모두 성공하면 결과는 `logs/automated-test-results.md`에 자동 기록됩니다. 실제 Pages 검증과 모의 테스트를 구분합니다.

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

## 10. 개발 기술 선택 이유 및 평가 문항별 예상 질의응답

첨부 미션 평가표의 4개 평가 영역, 총 15개 문항에 대한 설명이다. 실제 프로젝트 소스와 기능을 기준으로 정리하였다.

### 항목 1. 프로그램 기능 구현 (5문항)

#### 1-1. 브라우저 창을 줄이면 모바일 레이아웃으로 변경되는가?

- **예상 답변:** 기본 스타일은 모바일 화면을 기준으로 세로 배치한다. 화면 폭이 768px 이상이면 햄버거 버튼과 일반 가로 빠른 이동 메뉴를 함께 표시하며 Hero/소개 가로 배치를 적용하고, 1024px 이상이면 Hero 간격과 섹션 여백 등을 조정한다. 프로젝트 카드는 Grid의 `auto-fit`과 `minmax()`를 이용하여 가용 공간에 맞게 배치한다.
- 확인 위치: [css/style.css — 반응형 미디어 쿼리](css/style.css#L163-L184), [실제 반응형 비교 도구](https://kksdooly9-cell.github.io/first-webpage/tests/responsive-preview.html).
- 시연: 390px → 768px → 1024px로 변경하여 메뉴 및 Hero 배치를 비교한다.

#### 1-2. 다크/라이트 모드 전환 및 새로고침 후 유지가 가능한가?

- **예상 답변:** 테마 버튼을 누르면 `theme`을 바꾸고 `localStorage`의 `theme` 키에 저장한다. `renderTheme()`가 HTML의 `data-theme`, 버튼 문구, 접근성 속성을 갱신한다. 새로고침하면 `readThemePreference()`가 저장값을 읽어 테마를 유지하며, 저장값이 없거나 접근이 차단되면 시스템의 기본 테마를 사용한다.
- 확인 위치: [js/main.js — 테마](js/main.js#L91-L120), [css/style.css — 테마 변수](css/style.css#L2-L40).
- 시연: 다크 모드 클릭 → 새로고침 → 다크 모드 유지 → 라이트 모드 복귀.

#### 1-3. 햄버거 메뉴, 스크롤 애니메이션, 맨 위로 가기 버튼이 동작하는가?

- **예상 답변:** 모바일과 PC에서 햄버거 클릭 시 `active` 클래스와 `aria-expanded`를 변경하고 아이콘을 X로 바꾸며 메뉴 링크 선택, 버튼 재클릭, 외부 클릭, Esc 키로 자동 닫힌다. `IntersectionObserver`는 임계값 0.2로 각 구역의 화면 진입을 관찰하고 `show` 클래스로 등장 효과를 적용한다. 스크롤이 60px 이상이면 헤더 스타일을 변경하고, 300px 이상이면 맨 위로 가기 버튼을 표시한다.
- 확인 위치: [js/main.js — 메뉴와 스크롤](js/main.js#L26-L90), [스크롤 애니메이션](js/main.js#L152-L164).
- 시연: 모바일·PC 메뉴 열기/닫기 → 소개 이동 → 스크롤 → 맨 위 버튼 클릭.

#### 1-4. GitHub API 데이터 표시와 로딩/오류/빈 상태를 구분하는가?

- **예상 답변:** `fetchProjects()`에서 본인 GitHub 공개 저장소를 요청한다. 요청 중에는 로딩 스피너, 정상 응답에 저장소가 있으면 카드, 표시할 저장소가 없으면 빈 상태 문구, 실패하면 오류 문구와 다시 시도 버튼을 표시한다. `projectState.status`를 이용하여 화면 상태를 구분한다.
- 확인 위치: [js/main.js — API 상태별 화면과 요청](js/main.js#L286-L359).
- 시연: 실제 사이트의 프로젝트 카드, 개발자 도구의 느린 네트워크/오프라인 설정 및 재시도, 선택 자동 테스트의 빈 응답 모의 검증. 모의 응답은 실제 저장소 데이터가 아니다.

#### 1-5. 필수 입력 누락과 이메일 오류에 즉각 피드백하는가?

- **예상 답변:** 입력 또는 제출 시 `checkField()`가 이름·이메일·메시지의 빈 값과 이메일 정규식 조건을 확인한다. 오류 메시지와 `invalid` 클래스, `aria-invalid`를 갱신하며 제출 시 첫 오류 필드에 포커스를 이동한다. 정상 입력 후 Formspree 주소가 설정되어 있으면 POST 요청을 보내며 서버의 성공 응답이 있을 때만 접수 안내와 폼 초기화를 한다. 미설정 또는 실패 시 입력을 보존한다. 실제 배포 환경의 테스트 메시지 서버 접수 및 사용자 메일함 도착까지 확인하였다.
- 확인 위치: [js/main.js — 폼 유효성 검사](js/main.js#L166-L257), [index.html — 문의 폼](index.html#L100-L121).
- 시연: 빈 폼 제출 → 잘못된 이메일 입력 → 정상 입력 후 수신 설정 안내(미설정) 또는 실제 접수(설정된 경우) → 모의 성공/실패 테스트.

### 항목 2. 개발 기술 및 기본 원리 (4문항)

#### 2-1. HTML, CSS, JavaScript 파일을 분리한 이유는 무엇인가?

| 파일 | 역할 |
|---|---|
| `index.html` | 콘텐츠와 화면 구조, 시맨틱 태그, 입력 폼 |
| `css/style.css` | 색상, 글꼴, 레이아웃, 반응형 디자인 |
| `js/main.js` | 이벤트 처리, 상태 관리, API 호출, 화면 갱신 |

- **예상 답변:** 구조, 디자인, 동작을 분리하면 코드의 책임이 명확해지고 수정·재사용·유지보수가 쉽다. HTML은 외부 CSS 파일을 연결하고, 외부 JS 파일에 `defer`를 지정하여 HTML 파싱 이후에 실행한다.
- 확인 위치: [index.html — 외부 파일 연결](index.html#L1-L10).

#### 2-2. 시맨틱 태그를 선택한 기준은 무엇인가?

| 태그 | 이 프로젝트의 선택 이유 |
|---|---|
| `header` | 상단 로고와 메뉴 |
| `nav` | 페이지 탐색 링크 |
| `main` | 페이지의 핵심 콘텐츠 |
| `section` | Hero, About, Skills, Projects, Contact의 주제별 영역 |
| `article` | 각각 독립적으로 이해할 수 있는 저장소 카드 |
| `footer` | 저작권과 하단 링크 |

- **예상 답변:** 화면 모양만이 아니라 콘텐츠의 의미와 역할을 기준으로 태그를 선택하였다. 이렇게 하면 개발자와 보조기술이 문서 구조를 쉽게 이해할 수 있어 접근성과 유지보수성이 좋아진다.
- 확인 위치: [index.html](index.html), [js/main.js — article 카드](js/main.js#L276-L285).

#### 2-3. CSS 변수(:root)를 사용한 이유와 장점은 무엇인가?

- **예상 답변:** `:root`에 `--color-bg`, `--color-text`, `--font-main`, 여백 등의 공통 값을 정의하고 여러 스타일에서 `var()`로 사용한다. 중복된 값을 일일이 수정하지 않아도 되고, `[data-theme="dark"]`에서 색상 변수를 재정의하면 전체 테마를 일관되게 전환할 수 있다.
- 확인 위치: [css/style.css — 공통 및 다크 테마 변수](css/style.css#L1-L40).

#### 2-4. onclick 인라인 속성 대신 addEventListener를 선택한 이유는 무엇인가?

| 비교 | HTML의 onclick 인라인 속성 | JavaScript의 addEventListener |
|---|---|---|
| 코드 위치 | HTML 속성 | JavaScript 파일 |
| 구조와 동작 분리 | 동작 코드가 HTML에 섞이기 쉬움 | 분리하여 관리 가능 |
| 동일 이벤트 처리기 | 속성에 지정한 단일 처리기 중심 | 서로 다른 복수 처리기 등록 가능 |
| 유지보수 | HTML과 동작 코드가 결합됨 | JS에서 일관되게 관리 |

- **예상 답변:** HTML을 구조에 집중시키고 모든 이벤트를 JavaScript 파일에서 관리하기 위해 `addEventListener()`를 선택하였다. 버튼 클릭, 스크롤, 입력, 제출, 언어 변경 등 다양한 이벤트를 각각 등록할 수 있다.
- 확인 위치: [js/main.js — 메뉴 이벤트](js/main.js#L26-L78), [폼 이벤트](js/main.js#L203-L257).

### 항목 3. JavaScript 및 레이아웃 응용 (4문항)

#### 3-1. 이벤트 → 상태 변경 → 화면 업데이트 흐름을 코드로 설명할 수 있는가?

- **예상 답변:** 다크 모드를 예로 들면, 사용자의 버튼 클릭이 이벤트이고, `theme` 변수의 변경과 저장이 상태 변경이며, `renderTheme()` 호출을 통한 HTML 속성·버튼 표시 변경이 화면 업데이트이다.
- 실제 흐름: `themeToggle.addEventListener('click', ...)` → `theme` 변경 → `localStorage.setItem()` → `renderTheme()` → `data-theme`에 따른 CSS 적용.
- 확인 위치: [js/main.js — 테마 상태 흐름](js/main.js#L91-L120).

#### 3-2. async/await와 try/catch를 이용하여 API 성공과 실패를 어떻게 분기하는가?

- **예상 답변:** `async` 함수 내에서 `await fetch()`와 `await response.json()`으로 비동기 요청 및 응답 처리를 순서대로 작성한다. `response.ok`를 확인하고 HTTP 오류 또는 잘못된 응답 형식은 예외를 발생시킨다. 성공 시 저장소 목록에 따라 `success` 또는 `empty` 상태를 설정하며, 네트워크 오류나 예외는 `catch`에서 `error` 상태로 변경한다. `setProjectState()`가 화면을 다시 렌더링한다.
- 확인 위치: [js/main.js — fetchProjects()](js/main.js#L317-L350).

#### 3-3. map, filter를 사용하여 GitHub 데이터를 카드 UI로 변환하는 절차는 무엇인가?

1. `fetch()`로 GitHub API에 요청하고 `response.json()`으로 배열을 얻는다.
2. `data.filter(...).map(...)`으로 포크·이름 없는 항목을 제외하고 카드에 필요한 5개 필드만 추출하여 기본값을 설정한다. 다음 페이지까지 가공한 목록을 합친다.
3. `updateLanguageOptions()`에서 언어 목록을 생성한다.
4. `renderProjects()`에서 선택한 언어로 저장소를 다시 `filter()`한다.
5. `filtered.map(createCard)`로 각 저장소를 카드 HTML 문자열로 변환한다.
6. `join('')`으로 HTML을 연결하고 `projectList.innerHTML`에 적용한다.

- **예상 답변:** filter는 조건에 맞는 데이터를 골라내는 배열 메서드이며, map은 배열의 각 항목을 새로운 형태로 변환하는 메서드이다. 이 두 방법을 사용하여 필요한 저장소만 실제 프로젝트 카드로 표시한다.
- 확인 위치: [js/main.js — 카드 생성·필터](js/main.js#L276-L316), [API 데이터 수집](js/main.js#L317-L350).

#### 3-4. Flexbox와 Grid를 어디에 사용했으며 각각 선택한 이유는 무엇인가?

| 구분 | 적용 위치 | 선택 이유 |
|---|---|---|
| Flexbox | 메뉴(`.nav`), Hero, About, 기술 목록 등 | 가로 또는 세로 한 축을 중심으로 요소를 정렬하기에 적합 |
| Grid | 프로젝트 목록(`.project-list`) | 행과 열에 여러 카드를 배치하고 가용 폭에 따라 열 개수를 자동 조절하기에 적합 |

- **예상 답변:** 메뉴는 한 방향 정렬이 중요하여 Flexbox를 선택하였다. 프로젝트 카드는 여러 행과 열로 배열해야 하므로 Grid의 `repeat(auto-fit, minmax(min(100%, 260px), 1fr))`를 사용하여 반응형 카드 레이아웃을 구성하였다.
- 확인 위치: [css/style.css — 메뉴 Flexbox](css/style.css#L51), [프로젝트 Grid](css/style.css#L112), [미디어 쿼리](css/style.css#L163-L184).

### 항목 4. 상태 관리 및 설계 방식 (2문항)

#### 4-1. STATE 객체를 별도로 관리하는 이유는 무엇이며 개별 변수로 처리하면 안 되는가?

실제 JS 상태 객체는 다음과 같다.

```javascript
let projectState = { status: 'loading', repos: [], filter: '' };
const setProjectState = (newState) => {
  projectState = { ...projectState, ...newState };
  renderProjects();
};
```

| 속성 | 역할 |
|---|---|
| `status` | 로딩, 성공, 오류, 빈 상태 |
| `repos` | 받아온 공개 저장소 목록 |
| `filter` | 선택된 프로젝트 언어 |

- **예상 답변:** 관련 상태를 객체로 묶으면 현재 상태를 한눈에 확인하고 `setProjectState()`를 통해 변경과 렌더링을 일관되게 처리할 수 있다. 개별 변수로 구현하는 것도 가능하지만 연관된 값이 많아질수록 동기화와 유지보수가 어려워진다. 단순한 테마 값은 개별 변수 `theme`으로 관리하고, 상태가 여러 개인 프로젝트 영역은 객체로 관리하였다.
- 확인 위치: [js/main.js — projectState](js/main.js#L260-L264), [상태에 따른 화면 렌더링](js/main.js#L286-L303).

#### 4-2. 모바일 퍼스트로 설계한 이유는 무엇인가?

- **예상 답변:** 좁은 모바일 화면에서 필요한 기본 콘텐츠와 레이아웃을 먼저 정의한 뒤, 더 넓은 화면에서 미디어 쿼리의 `min-width: 768px` 및 `min-width: 1024px` 조건을 통해 배치와 간격을 확장하였다. 이를 통해 기본 스타일의 중복을 줄이고 작은 화면부터 넓은 화면까지 단계적으로 대응할 수 있다.
- 확인 위치: [css/style.css — 기본 Hero 스타일](css/style.css#L76), [모바일 퍼스트 미디어 쿼리](css/style.css#L163-L184).

### 평가 준비 및 검증 범위

- 실제 GitHub Pages의 주요 기능 및 7개 화면 폭은 앞서 확인하였으며, 2026-12-18에 동일한 프로그램 소스임을 다시 확인하였다.
- 로딩·성공·오류·빈 상태, 재시도, 포크 제외, 언어 필터, 비정상 응답, 페이지네이션, 문의 폼 등은 모의 API 및 DOM 환경을 사용한 JavaScript 로직 검증도 실시하였다. 12개 테스트 그룹이 통과했으며, 이는 전체 실제 브라우저 자동 테스트 결과가 아니다.
- 실제 브라우저 증빙 및 재현 방법은 7절과 [검증 기록](logs/review-verification.md)을 참고한다. 평가 문항 2~4는 코드를 보며 기술 선택 이유를 직접 설명할 수 있도록 위 예상 답변을 연습한다.
