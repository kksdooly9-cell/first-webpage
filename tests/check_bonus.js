/* Node.js 단독 검증: 실제 이메일/GitHub 요청 없이 보너스 기능 로직 확인 */
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, '..', 'js/main.js'), 'utf8');
const part = (start, end) => source.slice(source.indexOf(start), end ? source.indexOf(end) : undefined);
function element() {
  const attrs = {}, events = {}, classes = new Set();
  return {
    attrs, events, dataset: {}, textContent: '', innerHTML: '', children: [], disabled: false,
    setAttribute(k,v) { attrs[k]=v; }, removeAttribute(k) { delete attrs[k]; },
    addEventListener(k,fn) { events[k]=fn; }, removeEventListener(k) { delete events[k]; },
    classList: { add(k){classes.add(k);}, remove(k){classes.delete(k);}, contains(k){return classes.has(k);}, toggle(k,v){v ? classes.add(k) : classes.delete(k);} },
    replaceChildren(...items) { this.children=items; },
    querySelectorAll() { return this.children; }, contains(x) { return this.children.includes(x); }
  };
}
function media(matches) { const m=element(); m.matches=matches; m.change=value=>{m.matches=value;m.events.change?.({matches:value});}; return m; }
async function main() {
  // 1. 테마 + 타이핑: 저장값, 실시간 변화, 모션 제한, 글자 단위 및 종료
  const root=element(), themeToggle=element(), system=media(true), motion=media(false);
  const original=element(), animated=element(), typewriter=element(), timers=new Map();
  original.textContent='한 글자씩';
  typewriter.querySelector=sel=>sel==='.typewriter-reserve'?original:animated;
  let seq=0, saved=null;
  const context=vm.createContext({root,themeToggle,reduceMotion:motion,
    document:{querySelector:()=>typewriter},window:{matchMedia:()=>system},
    localStorage:{getItem:()=>saved,setItem:(k,v)=>{saved=v;}},
    setTimeout:fn=>{timers.set(++seq,fn);return seq;},clearTimeout:id=>timers.delete(id)});
  vm.runInContext(part('// 4. 시스템', '// 5. 화면에'),context);
  assert.equal(root.dataset.theme,'dark');
  system.change(false);assert.equal(root.dataset.theme,'light');
  themeToggle.events.click();assert.equal(saved,'dark');
  system.change(true);system.change(false);assert.equal(root.dataset.theme,'dark');
  assert.equal(animated.textContent,'한');
  const tick=()=>{const [id,fn]=timers.entries().next().value;timers.delete(id);fn();};
  tick();assert.equal(animated.textContent,'한 ');
  while(timers.size)tick();
  assert.equal(typewriter.classList.contains('is-typing'),false);
  assert.equal(original.textContent,'한 글자씩');
  motion.change(true);vm.runInContext('startTypewriter()',context);assert.equal(timers.size,0);
  console.log('PASS: 시스템 테마 자동 변경 / 수동 선택 우선 / 글자별 타이핑 / 모션 감소');
  // 2. 실제 프로그램의 프로젝트 함수: 버튼 생성과 상태/목록 업데이트
  const projectList=element(), filterBar=element(), languageFilter=element();
  const api=vm.createContext({projectList,filterBar,languageFilter,document:{createElement:element},URL,
    GITHUB_USER:'demo',API_URL:'https://api.github.com/demo/repos?',console:{warn(){}},
    fetch:async()=>({ok:true,json:async()=>[
      {name:'css-project', language:'CSS', fork:false},
      {name:'js-project', language:'JavaScript', fork:false},
      {name:'fork-project', language:'CSS', fork:true}
    ], headers:{get:()=>''}})});
  vm.runInContext(part('// 7. GitHub API').replace(/fetchProjects\(\);\s*$/,''),api);
  await vm.runInContext('fetchProjects()',api);
  assert.deepEqual(Array.from(languageFilter.children, x=>x.textContent),['전체 언어','CSS','JavaScript']);
  const css=languageFilter.children[1];css.closest=()=>css;
  languageFilter.events.click({target:css});
  assert.equal(css.attrs['aria-pressed'],'true');
  assert.match(projectList.innerHTML,/css-project/);
  assert.doesNotMatch(projectList.innerHTML,/js-project|fork-project/);
  const all=languageFilter.children[0];all.closest=()=>all;
  languageFilter.events.click({target:all});
  assert.match(projectList.innerHTML,/js-project/);
  assert.equal(css.attrs['aria-pressed'],'false');
  console.log('PASS: filter/map 프로젝트 가공, 언어 버튼 선택 및 전체 복귀');
  // 3. 전송 설정 없는 경우에는 외부 요청 없음; 설정 후에도 모의 요청만 사용
  const fields={name:'검증 사용자',email:'tester@example.com',message:'검증 메시지'};
  const form=element(), successMessage=element(), submitButton=element(), contactNote=element();
  form.dataset.endpoint='';
  form.elements=Object.fromEntries(Object.entries(fields).map(([name,value])=>{
    const e=element(), group=element(), error=element();
    Object.assign(e,{name,value,focus(){},closest:()=>group});
    group.querySelector=()=>error;
    return [name,e];
  }));
  form.querySelector=()=>submitButton;
  form.reset=()=>Object.values(form.elements).forEach(e=>e.value='');
  let requests=0, responseMode=503, resolveRequest;
  const contact=vm.createContext({form,successMessage,document:{querySelector:()=>contactNote},
    FormData:class {constructor(f){this.data=Object.values(f.elements).map(e=>e.value);}},
    AbortController,setTimeout,clearTimeout,fetch:async(url,options)=>{
      requests++;assert.equal(url,'https://formspree.io/f/mockbonus');assert.equal(options.method,'POST');
      assert.equal(options.headers.Accept,'application/json');
      assert.deepEqual(Array.from(options.body.data),Object.values(fields));
      if(responseMode==='pending')return new Promise(resolve=>{resolveRequest=resolve;});
      if(responseMode==='network')throw new Error('offline');
      return {ok:responseMode===200};
    }});
  vm.runInContext(part('// 6. 문의 폼','// 7. GitHub API'),contact);
  const submit=()=>form.events.submit({preventDefault(){}});
  await submit();assert.equal(requests,0);assert.match(successMessage.textContent,/수신 설정/);
  form.dataset.endpoint='https://formspree.io/f/mockbonus';
  await submit();assert.equal(requests,1);assert.match(successMessage.textContent,/실패/);
  assert.equal(form.elements.message.value,fields.message);
  responseMode='network';await submit();assert.match(successMessage.textContent,/확인하지 못했습니다/);
  responseMode='pending';const inFlight=submit();await submit();assert.equal(requests,3);
  assert.equal(submitButton.disabled,true);
  resolveRequest({ok:true});await inFlight;
  assert.equal(successMessage.dataset.state,'success');assert.equal(submitButton.disabled,false);
  assert.equal(form.elements.message.value,'');
  console.log('PASS: Formspree 미설정 차단 / HTTP·네트워크 실패 / 중복 방지 / 모의 전송 성공');
}
main().catch(error=>{console.error(error);process.exitCode=1;});
