"""Mission 1 로컬 자동 검증. GitHub 및 Formspree 대신 명시적인 모의 응답을 사용하며 실제 이메일은 발송하지 않는다.
Windows: python -m pip install playwright; python -m playwright install chromium
         python tests/check_mission.py
환경변수 CHROME_EXECUTABLE 지정 시 설치된 Chromium 실행 파일을 사용한다.
"""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import os
from datetime import datetime
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'images' / 'evidence'
EVIDENCE.mkdir(parents=True, exist_ok=True)
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}/'
pattern = 'https://api.github.com/users/kksdooly9-cell/repos?**'
fixture = [
    dict(name='sample-html', description='테스트용 가상 데이터 (실제 GitHub 저장소 아님)', language='HTML', html_url='https://github.com/kksdooly9-cell', stargazers_count=0, fork=False),
    dict(name='sample-css', description='테스트용 CSS 필터 확인', language='CSS', html_url='https://github.com/kksdooly9-cell', stargazers_count=0, fork=False),
    dict(name='sample-js', description='테스트용 JavaScript 필터 확인', language='JavaScript', html_url='https://github.com/kksdooly9-cell', stargazers_count=0, fork=False),
    dict(name='excluded-fork', description='포크 제외 검증용', language='HTML', html_url='https://github.com/kksdooly9-cell', stargazers_count=0, fork=True),
]
results=[]
layout=[]
def record(label):
    results.append('PASS: ' + label)
    print(results[-1], flush=True)
def reveal(page):
    for section in page.locator('.reveal').all():
        section.scroll_into_view_if_needed()
        page.wait_for_timeout(620)
    page.evaluate('window.scrollTo(0,0)')
    page.wait_for_timeout(300)
def shot(page, name, full=False):
    page.screenshot(path=EVIDENCE/f'{name}.jpg', full_page=full, animations='disabled', type='jpeg', quality=88)
def loaded(page):
    page.locator('.card').first.wait_for()
def scroll(page,y):
    page.evaluate('(y) => window.scrollTo(0,y)', y)
    page.wait_for_function('(y)=>window.scrollY===y', arg=y)
    page.wait_for_timeout(400)

def mock(page):
    page.route(pattern,lambda route: route.fulfill(json=fixture))

try:
    with sync_playwright() as p:
        executable=os.environ.get('CHROME_EXECUTABLE')
        browser=p.chromium.launch(headless=True, **({'executable_path':executable} if executable else {}))
        page=browser.new_page(viewport={'width':1440,'height':1000}, color_scheme='light', reduced_motion='no-preference')
        errors=[]
        page.on('pageerror', lambda err: errors.append(str(err)))
        mock(page)
        page.goto(base)
        loaded(page)
        assert page.locator('.card').count()==3
        assert page.locator('img.profile-img').evaluate('(img) => img.complete && img.naturalWidth > 0')
        assert page.locator('script[defer]').count()==1
        assert page.locator('main > section').count()==5 and page.locator('footer').count()==1
        assert page.locator('h1').count()==1
        assert page.locator('label[for]').count()==3
        assert page.locator('.nav').evaluate("e => getComputedStyle(e).display")=='flex'
        assert page.locator('.project-list').evaluate("e => getComputedStyle(e).display")=='grid'
        assert page.locator('script:not([src])').count()==0
        assert page.locator('[onclick], [style]').count()==0
        record('시맨틱 6개 구역, h1, label, 이미지, defer, 외부 파일, Flexbox, Grid 확인')
        reveal(page)
        shot(page,'desktop-1440',full=True)
        # 정확한 브레이크포인트 전후와 대표 모바일 폭을 실제 CSS로 비교한다.
        for width,height in [(320,844),(390,844),(767,900),(768,900),(1023,900),(1024,900),(1440,1000)]:
            page.set_viewport_size({'width':width,'height':height})
            scroll(page,0)
            measure=page.evaluate('''() => ({width:innerWidth,content:document.documentElement.scrollWidth,
                hero:getComputedStyle(document.querySelector('.hero')).flexDirection,
                gap:getComputedStyle(document.querySelector('.hero')).gap,
                nav:getComputedStyle(document.querySelector('.desktop-nav')).display,
                columns:getComputedStyle(document.querySelector('.project-list')).gridTemplateColumns.split(' ').length})''')
            assert measure['content']<=width, f'overflow {width}: {measure}'
            assert page.locator('.hamburger').is_visible()
            assert not page.locator('.nav-menu').is_visible()
            assert measure['hero']==('column' if width<768 else 'row')
            assert measure['gap']==('44px' if width<1024 else '70px')
            assert measure['nav']==('none' if width<768 else 'flex')
            # auto-fit은 실제 카드 너비와 여백으로 열 수를 정한다.
            expected_cols=1 if width< 767 else (2 if width<=768 else 3)
            assert measure['columns']==expected_cols, measure
            layout.append((width,measure['content'],measure['hero'],measure['nav'],measure['gap'],measure['columns']))
            if width in [390,768,1024,1440]:
                shot(page,f'viewport-{width}')
                page.locator('#projects').scroll_into_view_if_needed()
                page.wait_for_timeout(650)
                # section 머리가 고정 헤더에 가려지지 않도록 앵커와 같은 위치로 이동
                page.evaluate("document.querySelector('#projects').scrollIntoView({behavior:'instant'})")
                page.wait_for_timeout(400)
                shot(page,f'projects-{width}')
        record('320/390/767/768/1023/1024/1440px 가로 넘침 없음; 768px 메뉴/방향, 1024px 간격, 카드 열 검증')
        page.locator('.filter-button[data-language="CSS"]').click()
        assert page.locator('.filter-button[data-language="CSS"]').get_attribute('aria-pressed')=='true'
        assert page.locator('.card').count()==1 and 'sample-css' in page.locator('.card').inner_text()
        page.locator('.filter-button[data-language=""]').click()
        assert page.locator('.filter-button[data-language=""]').get_attribute('aria-pressed')=='true' and page.locator('.card').count()==3
        record('API 성공, fork 제외, 언어 필터')
        scroll(page,0)
        page.locator('.theme-toggle').click()
        assert page.locator('html').get_attribute('data-theme')=='dark'
        assert page.evaluate("localStorage.getItem('theme')")=='dark'
        page.reload();loaded(page)
        assert page.locator('html').get_attribute('data-theme')=='dark'
        shot(page,'theme-dark')
        record('다크 모드 전환 및 새로고침 유지')
        page.locator('.theme-toggle').click()
        assert page.locator('html').get_attribute('data-theme')=='light'
        assert page.locator('.theme-toggle').get_attribute('aria-pressed')=='false'
        record('라이트 모드 복귀 및 버튼 aria-pressed 갱신')
        # 실제 localStorage 접근 차단을 흉내 낸 새 브라우저 컨텍스트.
        blocked=browser.new_page(viewport={'width':390,'height':844},color_scheme='light')
        blocked_errors=[]
        blocked.on('pageerror',lambda err:blocked_errors.append(str(err)))
        blocked.add_init_script("Object.defineProperty(window, 'localStorage', {get(){throw new DOMException('blocked','SecurityError')}})")
        mock(blocked); blocked.goto(base); loaded(blocked)
        assert blocked.locator('html').get_attribute('data-theme')=='light'
        blocked.locator('.theme-toggle').click()
        assert blocked.locator('html').get_attribute('data-theme')=='dark'
        shot(blocked,'theme-storage-blocked')
        blocked.reload();loaded(blocked)
        assert blocked.locator('html').get_attribute('data-theme')=='light' and not blocked_errors
        record('localStorage 읽기/쓰기 차단: 현재 화면 전환 가능, 새로고침 후 시스템 기본 테마, JS 오류 없음')
        blocked.close()
        system=browser.new_page(color_scheme='dark');mock(system);system.goto(base);loaded(system)
        assert system.locator('html').get_attribute('data-theme')=='dark'
        system.emulate_media(color_scheme='light')
        system.wait_for_function("document.documentElement.dataset.theme==='light'")
        system.locator('.theme-toggle').click()
        system.emulate_media(color_scheme='dark')
        system.emulate_media(color_scheme='light')
        assert system.locator('html').get_attribute('data-theme')=='dark'
        record('시스템 다크 모드 초기 감지·실시간 변경·사용자 선택 우선');system.close()
        typing=browser.new_page(reduced_motion='no-preference');mock(typing);typing.goto(base,wait_until='domcontentloaded')
        typing.wait_for_function("document.querySelector('.typewriter.is-typing .typewriter-text')?.textContent.length>0")
        assert typing.locator('.typewriter-text').inner_text()!=typing.locator('.typewriter-reserve').text_content()
        typing.wait_for_function("!document.querySelector('.typewriter').classList.contains('is-typing')")
        assert typing.locator('.typewriter-reserve').is_visible()
        typing.close();record('Hero 타이핑: 한 글자씩 표시 후 원문 유지')
        # 모든 이메일 POST는 모의 처리하여 실제 수신자에 전송하지 않는다.
        formspree_calls=[]
        send_mode={'status':503}
        def mock_submission(route):
            formspree_calls.append(route.request.method)
            route.fulfill(status=send_mode['status'], headers={'Access-Control-Allow-Origin':'*'}, json={'ok':send_mode['status']==200})
        page.route('https://formspree.io/f/**',mock_submission)
        page.locator('.contact-form').evaluate("e=>e.dataset.endpoint=''")
        page.locator('#contact').scroll_into_view_if_needed();page.wait_for_timeout(700)
        page.locator('button[type=submit]').click()
        assert page.locator('.form-group.invalid').count()==3
        assert page.locator('#name').evaluate('e=>e===document.activeElement')
        shot(page,'form-empty-errors')
        page.locator('#name').fill('검증 사용자')
        page.locator('#email').fill('not-email')
        assert '형식' in page.locator('#email-error').inner_text()
        shot(page,'form-email-error')
        page.locator('#email').fill('tester@example.com');page.locator('#message').fill('검증 메시지')
        page.locator('button[type=submit]').click()
        assert '수신 설정' in page.locator('.success-message').inner_text()
        assert page.locator('#name').input_value()=='검증 사용자' and not formspree_calls
        page.locator('.contact-form').evaluate("e=>e.dataset.endpoint='https://formspree.io/f/mockbonus'")
        page.locator('button[type=submit]').click()
        page.wait_for_function("document.querySelector('.success-message').textContent.includes('실패')")
        assert page.locator('#message').input_value()=='검증 메시지'
        send_mode['status']=200
        page.locator('button[type=submit]').click()
        page.wait_for_function("document.querySelector('.success-message').dataset.state==='success'")
        assert '정상적으로 접수' in page.locator('.success-message').inner_text()
        assert formspree_calls==['POST','POST']
        assert page.locator('#name').input_value()=='' and page.locator('.form-group.invalid').count()==0
        shot(page,'form-success')
        page.locator('button[type=submit]').click()
        assert page.locator('.success-message').inner_text()=='' and page.locator('.form-group.invalid').count()==3
        record('문의 폼 검증, 미설정 전송 차단, Formspree 모의 HTTP 오류·성공, 재제출 및 값 보존/초기화')
        for y in (59,60,299,300):
            scroll(page,y)
            assert ('scrolled' in page.locator('.header').get_attribute('class'))==(y>=60)
            assert ('show' in page.locator('.scroll-top').get_attribute('class'))==(y>=300)
        shot(page,'scroll-300')
        page.locator('.scroll-top').click();page.wait_for_function('window.scrollY===0')
        record('정확한 스크롤 경계 59/60px, 299/300px 및 맨 위 복귀')
        page.set_viewport_size({'width':390,'height':844});page.reload();loaded(page)
        page.locator('.hamburger').click()
        assert page.locator('.nav-menu').is_visible() and page.locator('.hamburger').get_attribute('aria-expanded')=='true'
        shot(page,'mobile-menu')
        page.keyboard.press('Escape'); assert not page.locator('.nav-menu').is_visible()
        page.locator('.hamburger').click();page.locator('.nav-menu a[href="#about"]').click()
        page.wait_for_function("Math.abs(document.querySelector('#about').getBoundingClientRect().top-86)<4")
        assert not page.locator('.nav-menu').is_visible()
        page.wait_for_function("document.querySelector('#about').classList.contains('show')")
        record('모바일 메뉴 열기, Esc 닫기, 앵커 이동 후 자동 닫기, aria-expanded, 스크롤 등장 애니메이션')
        # PC에서도 가로 메뉴와 햄버거 버튼을 함께 제공한다.
        for width in (768, 1024, 1440):
            page.set_viewport_size({'width':width,'height':900})
            scroll(page,0)
            assert page.locator('.desktop-nav').is_visible()
            assert page.locator('.hamburger').is_visible()
            assert not page.locator('.nav-menu').is_visible()
            page.locator('.hamburger').click()
            assert page.locator('.nav-menu').is_visible()
            assert page.locator('.hamburger').get_attribute('aria-expanded')=='true'
            assert page.locator('.nav-menu a').count()==5
            assert page.locator('.nav-menu a').all_text_contents()==page.locator('.desktop-nav a').all_text_contents()
            if width==1024: shot(page,'desktop-hamburger-menu')
            page.locator('.hamburger').click()
            assert not page.locator('.nav-menu').is_visible()
            page.locator('.hamburger').focus()
            page.keyboard.press('Enter')
            assert page.locator('.nav-menu a').first.evaluate('e=>e===document.activeElement')
            page.keyboard.press('Escape')
            assert page.locator('.hamburger').evaluate('e=>e===document.activeElement')
            page.locator('.hamburger').click()
            page.locator('h1').click()
            assert not page.locator('.nav-menu').is_visible()
            page.locator('.hamburger').click()
            page.locator('.nav-menu a[href="#skills"]').click()
            assert not page.locator('.nav-menu').is_visible()
            assert page.locator('#skills').evaluate('e=>e===document.activeElement')
        record('태블릿/PC 햄버거 메뉴: 5개 링크, 버튼 토글, Enter/Esc, 외부 클릭, 링크 이동 및 포커스')
        page.set_viewport_size({'width':390,'height':844})
        scroll(page,0)
        page.locator('.hamburger').click()
        page.set_viewport_size({'width':768,'height':900})
        assert not page.locator('.nav-menu').is_visible()
        assert page.locator('.hamburger').get_attribute('aria-expanded')=='false'
        record('768px 경계 변경 시 메뉴 상태 초기화')
        reduced=browser.new_page(reduced_motion='reduce');mock(reduced);reduced.goto(base);loaded(reduced)
        assert reduced.locator('#contact').evaluate("e=>getComputedStyle(e).opacity")=='1'
        assert not reduced.locator('.typewriter.is-typing').count() and reduced.locator('.typewriter-reserve').is_visible()
        reduced.close();record('모션 감소 설정에서 애니메이션 없이 콘텐츠 표시')
        # API의 네 가지 UI를 매번 실제 브라우저 렌더링으로 확인. 응답만 모의 처리한다.
        page.set_viewport_size({'width':1024,'height':900})
        page.unroute(pattern)
        state={'mode':'loading'}
        def handle(route):
            if state['mode']=='error': route.fulfill(status=403,json={'message':'API rate limit exceeded'})
            elif state['mode']=='network': route.abort()
            elif state['mode']=='empty': route.fulfill(json=[])
            elif state['mode']=='invalid': route.fulfill(json={'unexpected':'object'})
            elif state['mode']=='mapped':
                route.fulfill(json=[
                    dict(name='mapped-project', description=None, language=None,
                         html_url='https://github.com/kksdooly9-cell', stargazers_count=None,
                         fork=False, unused_field='제거할 필드'),
                    fixture[-1], None, dict(name='', fork=False)
                ])
            elif state['mode']=='pages':
                if 'page=2' in route.request.url: route.fulfill(json=fixture[1:])
                else: route.fulfill(json=fixture[:1],headers={'Link':'<https://api.github.com/users/kksdooly9-cell/repos?page=2>; rel="next"','Access-Control-Expose-Headers':'Link'})
            else: route.fulfill(json=fixture)
        page.route(pattern,handle)
        page.add_init_script("const originalFetch=window.fetch; window.fetch=async (...args)=>{await new Promise(r=>setTimeout(r,1800));return originalFetch(...args)}")
        def projects():
            page.evaluate("document.querySelector('#projects').scrollIntoView({behavior:'instant'})")
            page.wait_for_timeout(650)
        page.goto(base);projects();assert page.locator('.spinner').is_visible();shot(page,'api-loading');loaded(page);shot(page,'api-success')
        record('API 로딩 스피너 및 성공 카드')
        state['mode']='error';page.reload();page.get_by_text('프로젝트를 불러올 수 없습니다.').wait_for();projects();shot(page,'api-error')
        assert page.locator('.retry-btn').count()==1
        state['mode']='success';page.locator('.retry-btn').click();loaded(page)
        record('API HTTP 403 오류 및 다시 시도 성공')
        state['mode']='empty';page.reload();page.get_by_text('표시할 프로젝트가 없습니다.').wait_for();projects();shot(page,'api-empty')
        assert not page.locator('.filter-bar').is_visible();record('API 빈 상태 및 필터 숨김')
        for mode in ('network','invalid'):
            state['mode']=mode;page.reload();page.get_by_text('프로젝트를 불러올 수 없습니다.').wait_for()
        record('API 네트워크 장애 및 비정상 응답 형식 처리')
        state['mode']='pages';page.reload();loaded(page);assert page.locator('.card').count()==3
        record('API 페이지네이션: 다음 페이지 취합 및 fork 제외')
        state['mode']='mapped';page.reload();loaded(page)
        assert page.locator('.card').count()==1
        assert page.locator('.card h3').inner_text()=='mapped-project'
        assert page.locator('.card p').inner_text()=='아직 설명이 없어요.'
        assert page.locator('.card-lang').inner_text()=='기타'
        assert '★ 0' in page.locator('.card-meta').inner_text()
        assert page.evaluate('Object.keys(projectState.repos[0]).sort()')==sorted(
            ['name','description','language','html_url','stargazers_count'])
        assert page.locator('#language-filter .filter-button').all_text_contents()==['전체 언어','기타']
        page.locator('.filter-button[data-language="기타"]').click()
        assert page.locator('.card').count()==1
        record('API filter+map: 포크·이름 없는 항목 제외, 5개 필드 추출, 기본값과 기타 언어 필터')
        assert not errors,errors;record('모든 기본 흐름에서 JavaScript pageerror 0건')
        browser.close()
finally:
    server.shutdown()
lines=['# 자동 브라우저 검증 결과','',f'- 실행 일자: {datetime.now().astimezone().strftime("%Y-%m-%d")}','- 검증 환경: Chromium 헤드리스, 로컬 HTTP 서버','- API: GitHub 및 Formspree 테스트용 응답을 가로채 검증 (실제 API·수신·Pages 배포 검증이 아님)','- 증빙: `images/evidence/`에 저장한 실제 브라우저 캡처','',f'## 검증 결과 ({len(results)}개 테스트 그룹 통과)','']+['- '+r for r in results]+['','## 반응형 실측 결과','','| 화면폭(px) | 문서폭(px) | Hero 방향 | 기본 메뉴 표시 | Hero 간격 | 카드 열 수 (3개 가상 카드) |','|---:|---:|---|---|---:|---:|']+['| '+' | '.join(map(str,row))+' |' for row in layout]
(ROOT/'logs'/'automated-test-results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
