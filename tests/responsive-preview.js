/* 비교 도구에서만 동작: 부모가 프레임 크기·실측값을 확인한다. */
'use strict';
const preview = document.querySelector('#preview');
const width = document.querySelector('#width');
const blocked = document.querySelector('#blocked');
const measure = document.querySelector('#measure');
const inspect = () => {
  if (blocked.checked) {
    measure.textContent = `${width.value}px · sandbox로 저장소 차단: 테마를 변경하고 프레임 새로고침으로 유지 여부를 확인하세요.`;
    return;
  }
  try {
    const doc = preview.contentDocument;
    const win = preview.contentWindow;
    if (!doc?.querySelector('.hero')) return;
    const full = doc.documentElement.scrollWidth;
    const client = doc.documentElement.clientWidth;
    const hero = win.getComputedStyle(doc.querySelector('.hero'));
    const desktopNav = win.getComputedStyle(doc.querySelector('.desktop-nav')).display;
    const layout = hero.flexDirection === 'column' ? '세로' : '가로';
    const nav = desktopNav === 'none' ? '햄버거 메뉴' : '일반 메뉴 + 햄버거 메뉴';
    measure.textContent = `${win.innerWidth}px · 내용 ${client}px / 문서 ${full}px · ${full <= client ? '가로 넘침 없음' : '가로 넘침 있음'} · ${nav} · Hero ${layout} 배치 · 간격 ${hero.gap}`;
  } catch { measure.textContent = '프레임에 접근할 수 없습니다. 원본 사이트를 다시 여세요.'; }
};
width.addEventListener('change', () => {
  preview.width = width.value;
  requestAnimationFrame(inspect);
});
const refresh = () => {
  // allow-same-origin 미지정: 프레임 내부 localStorage 읽기와 쓰기는 SecurityError 발생.
  if (blocked.checked) preview.setAttribute('sandbox', 'allow-scripts');
  else preview.removeAttribute('sandbox');
  preview.src = `../index.html?preview=${Date.now()}`; // 직전 배포 캐시와 구분
};
blocked.addEventListener('change', refresh);
document.querySelector('#reset').addEventListener('click', refresh);
preview.addEventListener('load', inspect);
window.addEventListener('resize', inspect);
