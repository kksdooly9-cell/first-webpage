"""선택 검증 도구: 사이트 자체는 외부 라이브러리가 필요 없음.
실행: python -m pip install playwright / python -m playwright install chromium
      python tests/check_mission.py
GitHub 응답은 테스트용으로만 대체하며 실제 저장소 데이터가 아님.
"""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import os
import shutil
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}/'
pattern = 'https://api.github.com/users/kksdooly9-cell/repos?**'
fixture = [
    dict(name='first-webpage', description='테스트용 예시 데이터 (실제 GitHub 응답 아님)', language='HTML', html_url='https://github.com/kksdooly9-cell/first-webpage', stargazers_count=0, fork=False),
    dict(name='test-css', description='CSS 필터 검증용 가상 항목', language='CSS', html_url='https://github.com/kksdooly9-cell', stargazers_count=0, fork=False),
    dict(name='test-js', description='JavaScript 필터 검증용 가상 항목', language='JavaScript', html_url='https://github.com/kksdooly9-cell', stargazers_count=0, fork=False),
    dict(name='excluded-fork', description='포크 제외 검증용', language='HTML', html_url='https://github.com/kksdooly9-cell', stargazers_count=0, fork=True),
]
results=[]
def record(label):
    results.append('PASS: ' + label)
    print(results[-1])
def reveal(page):
    for section in page.locator('.reveal').all():
        section.scroll_into_view_if_needed()
        page.wait_for_timeout(620)
    page.evaluate('window.scrollTo(0,0)')
    page.wait_for_timeout(300)
def screenshot(page, name):
    reveal(page)
    page.screenshot(path=ROOT/'images'/name, full_page=True, animations='disabled')
def loaded(page):
    page.locator('.card').first.wait_for()

with sync_playwright() as p:
    executable=os.environ.get('CHROME_EXECUTABLE')
    browser=p.chromium.launch(headless=True, **({'executable_path':executable} if executable else {}))
    page=browser.new_page(viewport={'width':1440,'height':1000}, color_scheme='light', reduced_motion='no-preference')
    errors=[]
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.route(pattern, lambda route: route.fulfill(json=fixture))
    page.goto(base)
    loaded(page)
    assert page.locator('.card').count()==3
    assert page.locator('img.profile-img').evaluate('(img) => img.complete && img.naturalWidth > 0')
    assert page.locator('script[defer]').count()==1
    assert page.locator('main > section').count()==5 and page.locator('footer').count()==1
    assert page.locator('.nav').evaluate("(e) => getComputedStyle(e).display")=='flex'
    assert page.locator('.project-list').evaluate("(e) => getComputedStyle(e).display")=='grid'
    record('HTML 6개 구역 / 이미지 / defer / Flexbox / Grid')
    screenshot(page,'test-desktop.png')
    page.locator('#language-filter').select_option('CSS')
    assert page.locator('.card').count()==1 and 'test-css' in page.locator('.card').inner_text()
    page.locator('#language-filter').select_option('')
    record('API 성공, fork 제외, 언어 필터')
    page.locator('.theme-toggle').click()
    assert page.locator('html').get_attribute('data-theme')=='dark'
    page.reload();loaded(page)
    assert page.locator('html').get_attribute('data-theme')=='dark'
    screenshot(page,'test-dark.png')
    record('다크 모드 전환과 새로고침 유지')
    page.locator('.theme-toggle').click()
    page.locator('#contact').scroll_into_view_if_needed()
    page.wait_for_timeout(700)
    page.locator('button[type=submit]').click()
    assert page.locator('.form-group.invalid').count()==3
    page.locator('#name').fill('검증 사용자')
    page.locator('#email').fill('not-email')
    assert '형식' in page.locator('#email-error').inner_text()
    page.locator('#email').fill('tester@example.com')
    page.locator('#message').fill('검증 메시지')
    page.locator('button[type=submit]').click()
    assert '정상적으로 완료' in page.locator('.success-message').inner_text()
    assert page.locator('#name').input_value()==''
    record('빈 필수값, 잘못된 이메일, 입력 오류 해제 및 성공 문구')
    page.evaluate('window.scrollTo(0, 65)')
    page.wait_for_timeout(400)
    assert page.locator('.header').get_attribute('class').find('scrolled')>=0
    assert 'show' not in page.locator('.scroll-top').get_attribute('class')
    page.evaluate('window.scrollTo(0, 301)')
    page.wait_for_timeout(450)
    assert 'show' in page.locator('.scroll-top').get_attribute('class')
    page.locator('.scroll-top').click()
    page.wait_for_function('window.scrollY === 0')
    record('60px 헤더, 300px 맨 위로 버튼, 맨 위 이동')
    for width in [320,390,768,1024,1440]:
        page.set_viewport_size({'width':width,'height':900})
        page.wait_for_timeout(100)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'overflow {width}'
        assert page.locator('.hamburger').is_visible()==(width<768)
    record('320/390/768/1024/1440px 화면 가로 넘침 없음')
    page.set_viewport_size({'width':390,'height':844})
    page.evaluate('window.scrollTo(0,0)')
    page.locator('.hamburger').click()
    assert page.locator('.nav-menu').is_visible()
    page.locator('.hamburger').click()
    assert not page.locator('.nav-menu').is_visible()
    page.locator('.hamburger').click()
    page.locator('.nav-menu a[href="#about"]').click()
    page.wait_for_function("Math.abs(document.querySelector('#about').getBoundingClientRect().top - 86) < 4")
    assert not page.locator('.nav-menu').is_visible()
    assert 'show' in page.locator('#about').get_attribute('class')
    screenshot(page,'test-mobile.png')
    record('모바일 메뉴 열기, 닫기, 앵커 스크롤, 스크롤 애니메이션')
    assert not errors, errors
    record('정상 흐름에서 JavaScript pageerror 없음')
    # 4가지 API 화면: 로딩 상태를 별도의 요청 중 확인하고, 실패 후 재시도 성공
    state={'mode':'loading'}
    def handle(route):
        if state['mode']=='loading':
            # 요청이 완료되기 전 화면을 검사할 수 있도록 브라우저 탭 측에서 지연 처리
            route.fulfill(json=fixture)
        elif state['mode']=='error':
            route.fulfill(status=403, json={'message':'API rate limit exceeded'})
        elif state['mode']=='empty':
            route.fulfill(json=[])
        else:
            route.fulfill(json=fixture)
    page.unroute(pattern)
    page.route(pattern, handle)
    # JS fetch의 실제 네트워크 도착 전 지연을 주어 초기 로딩 UI를 검증
    page.add_init_script("const originalFetch=window.fetch; window.fetch=async (...args)=>{await new Promise(r=>setTimeout(r,1000));return originalFetch(...args)}")
    page.goto(base)
    assert page.get_by_text('프로젝트를 불러오는 중이에요...').is_visible()
    loaded(page)
    record('API 로딩 스피너 및 성공')
    state['mode']='error'
    page.reload()
    page.get_by_text('프로젝트를 불러올 수 없습니다.').wait_for()
    assert page.locator('.retry-btn').count()==1
    state['mode']='success'
    page.locator('.retry-btn').click()
    loaded(page)
    record('API 403 에러 메시지 및 재시도 성공')
    state['mode']='empty'
    page.reload()
    page.get_by_text('표시할 프로젝트가 없습니다.').wait_for()
    record('API 빈 상태')
    assert not errors, errors
    browser.close()
server.shutdown()
(ROOT/'logs'/'automated-test-results.md').write_text('# 기능 검증 결과\n\n- 검증 환경: Chromium, 로컬 HTTP 서버\n- GitHub API: 테스트용 모의 응답(실제 저장소 응답 아님)\n- 스크린샷: 모의 성공 응답을 사용해 촬영\n\n'+'\n'.join('- '+r for r in results)+'\n',encoding='utf-8')
