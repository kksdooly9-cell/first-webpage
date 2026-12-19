/* Mission 1: 순수 JavaScript로 이벤트 → 상태 → 화면 업데이트 실습 */
'use strict';

// 0. DOM 요소와 미션 기준값
const root = document.documentElement;
const header = document.querySelector('.header');
const hamburger = document.querySelector('.hamburger');
const navMenu = document.querySelector('.nav-menu');
const navLinks = document.querySelectorAll('a[href^="#"]');
const themeToggle = document.querySelector('.theme-toggle');
const scrollTopBtn = document.querySelector('.scroll-top');
const revealSections = document.querySelectorAll('.reveal');
const form = document.querySelector('.contact-form');
const successMessage = document.querySelector('.success-message');
const projectList = document.querySelector('.project-list');
const filterBar = document.querySelector('.filter-bar');
const languageFilter = document.querySelector('#language-filter');
const SCROLL_TOP_POINT = 300;
const NAV_CHANGE_POINT = 60;
const REVEAL_THRESHOLD = 0.2;
const GITHUB_USER = 'kksdooly9-cell';
const API_URL = `https://api.github.com/users/${GITHUB_USER}/repos?sort=updated&per_page=100`;
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const scrollBehavior = () => reduceMotion.matches ? 'auto' : 'smooth';

// 1. 햄버거 메뉴
const updateMenuButton = (isOpen) => {
  hamburger.setAttribute('aria-expanded', String(isOpen));
  hamburger.setAttribute('aria-label', isOpen ? '메뉴 닫기' : '메뉴 열기');
};
const closeMenu = (restoreFocus = false) => {
  navMenu.classList.remove('active');
  header.classList.remove('menu-open');
  updateMenuButton(false);
  if (restoreFocus === true) hamburger.focus();
};
hamburger.addEventListener('click', (event) => {
  const isOpen = navMenu.classList.toggle('active');
  header.classList.toggle('menu-open', isOpen);
  updateMenuButton(isOpen);
  // 키보드로 열었을 때 첫 메뉴로 바로 이동한다.
  if (isOpen && event.detail === 0) navMenu.querySelector('a').focus();
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && navMenu.classList.contains('active')) {
    closeMenu(true);
  }
});
// 메뉴와 버튼 밖을 클릭하거나 다른 곳으로 포커스가 이동하면 닫는다.
const closeOutside = (event) => {
  if (navMenu.classList.contains('active') &&
      !navMenu.contains(event.target) && !hamburger.contains(event.target)) {
    closeMenu();
  }
};
document.addEventListener('click', closeOutside);
document.addEventListener('focusin', closeOutside);
window.matchMedia('(min-width: 768px)').addEventListener('change', () => {
  closeMenu(navMenu.contains(document.activeElement));
});

// 2. 부드러운 스크롤
navLinks.forEach((link) => {
  link.addEventListener('click', (event) => {
    const target = document.querySelector(link.getAttribute('href'));
    if (!target) return;
    event.preventDefault();
    const fromDropdown = navMenu.contains(link);
    closeMenu();
    if (fromDropdown) {
      // 숨겨진 메뉴에 포커스가 남지 않도록 이동할 섹션에 포커스를 준다.
      target.setAttribute('tabindex', '-1');
      target.focus({ preventScroll: true });
    }
    target.scrollIntoView({ behavior: scrollBehavior() });
  });
});

// 3. 스크롤 기준에 따른 헤더 및 맨 위로 버튼
const updateScroll = () => {
  const y = window.scrollY;
  scrollTopBtn.classList.toggle('show', y >= SCROLL_TOP_POINT);
  header.classList.toggle('scrolled', y >= NAV_CHANGE_POINT);
};
window.addEventListener('scroll', updateScroll, { passive: true });
scrollTopBtn.addEventListener('click', () => {
  window.scrollTo({ top: 0, behavior: scrollBehavior() });
});
updateScroll();

// 4. 시스템 테마 감지 + 사용자가 직접 선택한 테마 우선
const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
const readThemePreference = () => {
  try {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark' || savedTheme === 'light') return savedTheme;
  } catch { /* 저장소가 차단되어도 현재 페이지에서는 전환 가능 */ }
  return null;
};
let manualTheme = readThemePreference();
let theme = manualTheme || (systemTheme.matches ? 'dark' : 'light');
const renderTheme = () => {
  root.dataset.theme = theme;
  themeToggle.textContent = theme === 'dark' ? '라이트 모드' : '다크 모드';
  themeToggle.setAttribute('aria-pressed', String(theme === 'dark'));
};
renderTheme();
systemTheme.addEventListener('change', (event) => {
  // 사용자가 직접 선택하지 않았다면 운영체제 설정 변경을 실시간 반영한다.
  if (manualTheme === null) {
    theme = event.matches ? 'dark' : 'light';
    renderTheme();
  }
});
themeToggle.addEventListener('click', () => {
  theme = theme === 'dark' ? 'light' : 'dark';
  manualTheme = theme;
  try { localStorage.setItem('theme', theme); } catch { /* 설정 저장 제한 */ }
  renderTheme();
});

// 4-1. Hero 타이핑: 각 글자를 일정 간격으로 표시하고 한 번만 실행한다.
const startTypewriter = () => {
  const typewriter = document.querySelector('.typewriter');
  const original = typewriter.querySelector('.typewriter-reserve');
  const animated = typewriter.querySelector('.typewriter-text');
  if (reduceMotion.matches) return;
  const chars = Array.from(original.textContent);
  let index = 0;
  let timer;
  const finish = () => {
    clearTimeout(timer);
    typewriter.classList.remove('is-typing');
    animated.textContent = '';
    reduceMotion.removeEventListener('change', onMotionChange);
  };
  const onMotionChange = (event) => { if (event.matches) finish(); };
  const typeNext = () => {
    if (index >= chars.length) {
      finish();
      return;
    }
    animated.textContent += chars[index++];
    timer = setTimeout(typeNext, 65);
  };
  typewriter.classList.add('is-typing');
  reduceMotion.addEventListener('change', onMotionChange);
  typeNext();
};
startTypewriter();

// 5. 화면에 20% 진입하면 구역을 한 번 나타나게 한다.
if ('IntersectionObserver' in window && !reduceMotion.matches) {
  root.classList.add('js-ready');
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('show');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: REVEAL_THRESHOLD });
  revealSections.forEach((section) => observer.observe(section));
}

// 6. 문의 폼: 입력 → 유효성 상태 변경 → 오류/성공 화면
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const rules = {
  name: (value) => value.trim() ? '' : '이름을 입력해 주세요.',
  email: (value) => {
    if (!value.trim()) return '이메일을 입력해 주세요.';
    return EMAIL_PATTERN.test(value.trim()) ? '' : '이메일 형식이 맞지 않아요. 예: hello@example.com';
  },
  message: (value) => value.trim() ? '' : '메시지를 입력해 주세요.'
};
const checkField = (input) => {
  const errorText = rules[input.name](input.value);
  const group = input.closest('.form-group');
  group.querySelector('.error-message').textContent = errorText;
  group.classList.toggle('invalid', errorText !== '');
  input.setAttribute('aria-invalid', String(errorText !== ''));
  return errorText === '';
};
// Formspree 공개 폼 URL만 허용한다. 설정이 없으면 전송하지 않는다.
const getContactEndpoint = () => {
  const endpoint = (form.dataset.endpoint || '').trim();
  return /^https:\/\/formspree\.io\/f\/[a-zA-Z0-9]+$/.test(endpoint) ? endpoint : '';
};
const contactNote = document.querySelector('#contact-note');
const submitButton = form.querySelector('button[type="submit"]');
const updateContactNote = () => {
  contactNote.textContent = getContactEndpoint()
    ? '입력 내용은 문의 전달을 위해 Formspree를 통해 전송됩니다.'
    : '아직 이메일 수신 설정이 완료되지 않아 실제 발송되지 않습니다.';
};
updateContactNote();
submitButton.disabled = false;
const setFormStatus = (state, message = '') => {
  successMessage.dataset.state = state;
  successMessage.textContent = message;
};
let sending = false;
form.addEventListener('input', (event) => {
  if (Object.hasOwn(rules, event.target.name)) checkField(event.target);
  if (!sending) setFormStatus('idle');
});
form.addEventListener('submit', async (event) => {
  event.preventDefault();
  if (sending) return;
  setFormStatus('idle');
  const { name, email, message } = form.elements;
  const fields = [name, email, message];
  const results = fields.map(checkField);
  if (!results.every((ok) => ok)) {
    fields[results.indexOf(false)].focus();
    return;
  }
  const endpoint = getContactEndpoint();
  if (!endpoint) {
    setFormStatus('error', '입력 검증은 통과했지만 이메일 수신 설정이 필요합니다. 메시지는 전송되지 않았습니다.');
    return;
  }
  // FormData는 필드가 비활성화되기 전에 생성한다.
  const data = new FormData(form);
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 15000);
  sending = true;
  submitButton.disabled = true;
  submitButton.textContent = '전송 중...';
  fields.forEach((field) => field.disabled = true);
  form.setAttribute('aria-busy', 'true');
  setFormStatus('sending', '메시지를 전송하고 있습니다.');
  try {
    const response = await fetch(endpoint, {
      method: 'POST',
      headers: { Accept: 'application/json' },
      body: data,
      signal: controller.signal
    });
    if (!response.ok) {
      setFormStatus('error', '전송 요청이 실패했습니다. 잠시 후 다시 시도해 주세요.');
      return;
    }
    setFormStatus('success', '메시지 전송 요청이 정상적으로 접수되었습니다.');
    form.reset();
    fields.forEach((field) => field.removeAttribute('aria-invalid'));
  } catch {
    setFormStatus('error', '전송 결과를 확인하지 못했습니다. 중복 전송을 피하려면 잠시 후 다시 시도해 주세요.');
  } finally {
    clearTimeout(timeout);
    sending = false;
    submitButton.disabled = false;
    submitButton.textContent = '보내기';
    fields.forEach((field) => field.disabled = false);
    form.setAttribute('aria-busy', 'false');
  }
});

// 7. GitHub API: 상태 변경 → 해당 UI 렌더링
let projectState = { status: 'loading', repos: [], filter: '' };
const setProjectState = (newState) => {
  projectState = { ...projectState, ...newState };
  renderProjects();
};
// GitHub에서 받아온 문자열이 HTML 코드로 실행되지 않도록 이스케이프
const escapeHTML = (value) => String(value ?? '').replace(/[&<>"']/g, (char) => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
}[char]));
const safeGithubUrl = (value) => {
  try {
    const url = new URL(value);
    if (url.protocol === 'https:' && url.hostname === 'github.com') return url.href;
  } catch { /* 잘못된 URL이면 프로필로 이동 */ }
  return `https://github.com/${GITHUB_USER}`;
};
const createCard = ({ name, description, language, html_url, stargazers_count }) => `
  <article class="card">
    <h3>${escapeHTML(name)}</h3>
    <p>${escapeHTML(description)}</p>
    <div class="card-meta">
      <span class="card-lang">${escapeHTML(language)}</span>
      <span>★ ${escapeHTML(stargazers_count)}</span>
    </div>
    <a href="${escapeHTML(safeGithubUrl(html_url))}" target="_blank" rel="noopener noreferrer">GitHub에서 보기</a>
  </article>`;
const renderProjects = () => {
  const { status, repos, filter } = projectState;
  projectList.setAttribute('aria-busy', String(status === 'loading'));
  filterBar.hidden = status !== 'success';
  if (status === 'loading') {
    projectList.innerHTML = '<div class="status"><div class="spinner" aria-hidden="true"></div><p>프로젝트를 불러오는 중이에요...</p></div>';
  } else if (status === 'error') {
    projectList.innerHTML = '<div class="status"><p>프로젝트를 불러올 수 없습니다.</p><p>네트워크 연결 또는 GitHub API 요청 제한을 확인해 주세요.</p><button type="button" class="btn retry-btn">다시 시도</button></div>';
  } else if (status === 'empty') {
    projectList.innerHTML = '<p class="status">표시할 프로젝트가 없습니다.</p>';
  } else {
    languageFilter.querySelectorAll('.filter-button').forEach((button) => {
      button.setAttribute('aria-pressed', String(button.dataset.language === filter));
    });
    const filtered = repos.filter((repo) => !filter || repo.language === filter);
    projectList.innerHTML = filtered.length ? filtered.map(createCard).join('') : '<p class="status">선택한 언어의 프로젝트가 없습니다.</p>';
  }
};
const updateLanguageOptions = (repos) => {
  const languages = [...new Set(repos.map((repo) => repo.language))].sort();
  // API 언어 목록을 버튼으로 생성하고 textContent로 안전하게 표시한다.
  languageFilter.replaceChildren(...['', ...languages].map((language) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'filter-button';
    button.dataset.language = language;
    button.textContent = language || '전체 언어';
    button.setAttribute('aria-pressed', String(language === ''));
    return button;
  }));
};
const fetchProjects = async () => {
  setProjectState({ status: 'loading', filter: '', repos: [] });
  try {
    const repos = [];
    let page = 1;
    while (true) {
      const response = await fetch(`${API_URL}&page=${page}`, { headers: { Accept: 'application/vnd.github+json' } });
      if (!response.ok) throw new Error(`GitHub 요청 실패: HTTP ${response.status}`);
      const data = await response.json();
      if (!Array.isArray(data)) throw new Error('GitHub 응답이 목록이 아닙니다.');
      // filter(): 포크 및 이름이 없는 항목을 제외한다.
      // map(): 화면에 필요한 다섯 가지 필드만 새 객체로 변환한다.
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
      // API의 다음 페이지가 있으면 이어서 가져온다.
      if (!/rel="next"/.test(response.headers.get('link') || '')) break;
      page += 1;
    }
    updateLanguageOptions(repos);
    setProjectState({ status: repos.length ? 'success' : 'empty', repos });
  } catch (error) {
    console.warn('GitHub API 요청을 완료하지 못했습니다.', error.message);
    setProjectState({ status: 'error', repos: [] });
  }
};
projectList.addEventListener('click', (event) => {
  if (event.target.closest('.retry-btn')) fetchProjects();
});
languageFilter.addEventListener('click', (event) => {
  const button = event.target.closest('.filter-button');
  if (!button || !languageFilter.contains(button)) return;
  setProjectState({ filter: button.dataset.language });
});
fetchProjects();
