# 미션 1 평가 보완 검증 결과

- 검증일: 2026-12-17 (한국시간)
- 정식 제출 저장소: https://github.com/kksdooly9-cell/first-webpage (`main`)
- 정식 배포 사이트: https://kksdooly9-cell.github.io/first-webpage/
- 배포 버전 확인: 770a036 커밋의 Pages 워크플로 #5([실행 기록](https://github.com/kksdooly9-cell/first-webpage/actions/runs/50078276046))가 Success (build, report-build-status, deploy); 브라우저에서 CSS·JS의 `?v=20261217-review` 참조를 확인함.
- 실제 검증: Chrome 1363×936, GitHub Pages와 동일 사이트의 반응형 비교 도구(iframe). 실측 폭은 브라우저의 가로 스크롤바/세로 스크롤바 공간으로 차이가 날 수 있음. 아래는 세로 스크롤바 15px 포함 프레임 기준.
- 첨부 평가의 #1~3 및 종합평가에 대응. #4~15의 개별 평가 내용은 첨부에 보이지 않아 원본 안내서의 전체 체크리스트 기준 및 기존 시험 기록을 참고함.

## 1. 실제 반응형 비교 결과

[비교 도구](https://kksdooly9-cell.github.io/first-webpage/tests/responsive-preview.html)에서 프레임 폭을 변경하고 표시된 실측치를 기록했다.

| 프레임 폭 | 내용폭 | 문서폭 | 메뉴 | Hero | Hero 간격 | 가로 넘침 |
|---:|---:|---:|---|---|---:|---|
| 320px | 305px | 305px | 햄버거 | 세로 | 44px | 없음 |
| 390px | 375px | 375px | 햄버거 | 세로 | 44px | 없음 |
| 767px | 752px | 752px | 햄버거 | 세로 | 44px | 없음 |
| 768px | 753px | 753px | 일반 | 가로 | 44px | 없음 |
| 1023px | 1008px | 1008px | 일반 | 가로 | 44px | 없음 |
| 1024px | 1009px | 1009px | 일반 | 가로 | 70px | 없음 |
| 1440px | 1425px | 1425px | 일반 | 가로 | 70px | 없음 |

- 767→768px: 세로 배치/햄버거에서 가로 배치/일반 메뉴로 전환함.
- 1023→1024px: Hero 간격 44px에서 70px로 변경됨.
- 768px의 제목 마지막 글자가 홀로 줄바꿈되는 현상을 발견하여 CSS의 제목 글자 크기와 `word-break: keep-all`을 보강하고, 최신 배포본에서 768px 제목이 자연스럽게 두 줄로 표시되는 것을 재확인함.
- 비교 캡처: `images/breakpoint-390-verified.jpg`, `images/breakpoint-768-verified.jpg`, `images/breakpoint-1024-verified.jpg`.

## 2. 실제 사이트 기능 점검

| 검증 항목 | 실제 확인 결과 |
|---|---|
| 배포 URL | 정상 접속, 제목 강관식 포트폴리오 |
| 프로필 이미지 | naturalWidth 400px 정상 로드 |
| GitHub API | 실제 `first-webpage` 카드(설명 웹페이지 꾸미기, CSS, 별 0) 표시 및 CSS 필터 선택 시 카드 1개 |
| 모바일 햄버거 | 클릭 시 `aria-expanded=true`, 소개 링크를 클릭하면 `false` 및 소개 섹션 등장 |
| 스크롤 애니메이션 | `#about`의 `show` 클래스 및 섹션 노출 확인 |
| 테마 저장 | 다크 모드 전환, 새로고침 이후 `data-theme=dark` 유지, 라이트 복귀 |
| 저장소 차단 | sandbox 차단 실습: `dark`로 변경 가능, 새로고침 후 `light`로 복귀 (시스템 라이트 설정) |
| 오류 폼 | 잘못된 이메일 실시간 오류, 빈 입력 3개 붉은 경계 및 이름 칸 포커스 |
| 정상 폼 | 테스트용 이름·메일·메시지 입력 후 성공 문구; 실제 발송 없음 |
| 연속 제출 개선 | 성공 직후 빈 상태에서 다시 제출하면 3개 오류 표시 및 성공 문구가 빈 문자열로 초기화됨 |
| 헤더, 맨 위 버튼 | 프로젝트 구역 scrollY=2289에서 `header scrolled`, `scroll-top show`; 맨 위로 클릭 이후 scrollY=0, `header`, 버튼 visibility=hidden |
| 콘솔 | 최신 Pages 기능 검증 시 사이트 JS 오류는 관찰되지 않았음. Chrome 확장 자체 메타데이터 오류는 별도로 관찰됨. |

API 응답 4종(로딩·성공·오류·빈 상태) 중 이번 실제 배포에서 로딩 및 성공을 확인했다. 오류/빈 상태·재시도는 기존 `logs/test-results.md` 및 기존 모의 응답 캡처에서 확인할 수 있다. 새 자동 테스트에는 HTTP 403, 네트워크 장애, 비정상 응답, 빈 응답, 페이지네이션, 정확한 스크롤 경계 테스트가 추가됐으나 현재 작업 환경에 Chromium 실행 파일이 없어 실행 완료하지 못했다. `node --check`와 Python 구문 분석은 정상 종료했다. 자동 테스트의 PASS 결과를 생성하지 않았다.

## 3. 증빙 이미지

- 실제 반응형 화면: 위 브레이크포인트 3종.
- [저장소 차단 다크 모드](../images/storage-blocked-dark.jpg) / [새로고침 이후 기본 모드](../images/storage-blocked-reload.jpg)
- [실제 API 성공](../images/api-success-live.jpg)
- [폼 성공](../images/form-success-final.jpg) / [빈 폼 다시 제출 시 성공 안내 제거](../images/form-errors-final.jpg)

모든 신규 이미지의 내용은 실제 Chrome의 배포 화면을 캡처한 것이다. 8개 이미지 커밋: `0448a59`. 과거 모의 응답 이미지는 따로 구분해 유지한다.
