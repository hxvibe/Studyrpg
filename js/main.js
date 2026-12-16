// 다섯 개의 문 - 첫 지역 '좌표 사막'
import * as THREE from 'three';
import { STAGES, judge, fromVertex, snap, stars, hintLevel, answerCurve, missLine, hintLine, landing } from './rules.js';
import { Panel, Button, INK, ICON, drawText, fit, wrap, parch, ribbon, star, check, rule, vertexForm, expanded, loadFonts, M } from './text.js';
import { U, BASE, load, loadManifest, manifest, actor, Dots, curveFn, buildGrid, buildLedge, buildObstacles, Shell, Sparks, mats } from './world.js';
import { buildRoom, buildDesert, sandIsle, wallWithDoor, perch, lectern } from './env.js';
import { Hand } from './hands.js';
import * as sound from './sound.js';

const $ = s => document.querySelector(s), TEST = new URLSearchParams(location.search).has('test');
const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), clamp = THREE.MathUtils.clamp;

// ── 저장 ──
const KEY = 'studyrpg.v1', save = { best: {}, scale: .9, mute: false };
try { Object.assign(save, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch { }
const store = () => { try { localStorage.setItem(KEY, JSON.stringify(save)); } catch { } };
const unlocked = () => { let n = 0; while (save.best[n]) n++; return Math.min(n, STAGES.length - 1); };

// ── 무대 ──
const renderer = new THREE.WebGLRenderer({ canvas: $('#game'), antialias: true, alpha: true, preserveDrawingBuffer: TEST });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.xr.enabled = true; renderer.xr.setReferenceSpaceType('local-floor');
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(46, 1, .05, 40);
scene.add(new THREE.HemisphereLight(0xe6e9ff, 0x9a7a5a, 2)); const sun = new THREE.DirectionalLight(0xffedd0, 2.2); sun.position.set(-1.5, 3, 2.5); scene.add(sun);
const room = new THREE.Group(); scene.add(room);          // 화면으로 할 때만 보이는 방
const board = new THREE.Group(); scene.add(board);
const G = new THREE.Group(); G.position.set(-1.12, BASE, 0); board.add(G);       // 좌표의 원점 = 대포의 회전축
const ledge = buildLedge(); G.add(ledge);
const preview = new Dots(150, .011, 0xffe58a, .95), ghost = new Dots(150, .009, 0x9fe8ff, .5), trail = new Dots(170, .012, 0xff9a3c), old = [0, 1, 2].map(i => new Dots(170, .008, 0xffc9a0, .5 - i * .13)), axis = new Dots(50, .009, 0x9fe8ff, .9), level = new Dots(60, .009, 0x9fe8ff, .9), sparks = new Sparks(90);
for (const d of [preview, ghost, trail, ...old, axis, level, sparks]) G.add(d.m);
const portal = new THREE.Group(); portal.visible = false; scene.add(portal);
let cannon, pitch, handle, ball, tic, gate, shellSrc, desert, starSrc; const actors = new Set();

// ── 독서대와 마법책: 퀘스트와 단추 ──
const stand = new THREE.Group(); stand.position.set(1.80, 0, .46); stand.rotation.y = -.60; board.add(stand); stand.add(lectern());
const desk = new THREE.Group(); desk.position.set(0, .86, 0); desk.rotation.x = .80; stand.add(desk);
const page = new THREE.Group(); page.rotation.x = -Math.PI / 2; page.position.y = .094; desk.add(page);
const left = new Panel(.315, .46, 640), right = new Panel(.315, .46, 640); for (const [p, x] of [[left, -.180], [right, .180]]) { p.mesh.scale.setScalar(.93); p.mesh.position.set(x, -.004, 0); } page.add(left.mesh, right.mesh);
const btn = {}, mk = (n, w, h, t, x, y, f, k, icon) => { const b = btn[n] = new Button(w, h, t, f, k); if (icon) b.set({ icon }); b.mesh.position.set(x, y, -.020); page.add(b.mesh); return b; }, hud = {};
mk('fire', .30, .115, '발사!', .02, -.345, () => fire(), 'fire'); mk('next', .30, .115, '다음 퀘스트', .02, -.345, () => go(S.i + 1), 'fire'); mk('prev', .085, .085, '', -.335, -.345, () => go(S.i - 1), 'wood', ICON.left); mk('skip', .085, .085, '', -.230, -.345, () => go(S.i + 1), 'wood', ICON.right); mk('mute', .085, .085, '', .300, -.345, () => setMute(!sound.isMuted()), 'wood', ICON.sound(true));
[2, 3, 4].forEach((k, i) => { mk('pick' + i, .285, .088, `y = ${M}x²+${k}x`, .180, .075 - i * .105, () => choose(i), 'card').mesh.position.z = .004; });
[['pm', .085, M, .010, 0, -.5], ['pp', .275, '+', .010, 0, .5], ['qm', .085, M, -.135, 1, -.5], ['qp', .275, '+', -.135, 1, .5]].forEach(([n, x, t, y, i, d]) => { mk(n, .075, .075, t, x, y, () => dial(i, d)).mesh.position.z = .004; });
function setMute(v) { save.mute = sound.mute(v); store(); btn.mute.set({ icon: ICON.sound(!save.mute) }); $('#hmute').textContent = save.mute ? '소리 켜기' : '소리 끄기'; }
// 석판 위의 두루마리: 지금의 식
const scroll = new Panel(1.16, .25, 1150); { const s = new THREE.Group(); s.position.set(3.72 * U, 4.02 * U + .085, -.10); s.add(scroll.mesh); for (const d of [-1, 1]) { const rod = new THREE.Mesh(new THREE.CylinderGeometry(.020, .020, .29, 7), mats.dark); rod.position.x = d * .59; s.add(rod); for (const e of [-1, 1]) { const k = new THREE.Mesh(new THREE.IcosahedronGeometry(.027, 0), mats.brass); k.position.set(d * .59, e * .155, 0); s.add(k); } } G.add(s); scroll.group = s; }
const bubble = new Panel(.92, .42, 1100); bubble.mesh.position.set(-1.50, 1.58, .30); bubble.mesh.rotation.y = .52; board.add(bubble.mesh);
const wrist = new Panel(.135, .050, 640); wrist.mesh.visible = false;
const banner = new Panel(1.5, .34, 1300), badge = new THREE.Group(); badge.position.set(2.5 * U, 2.55 * U, .34); badge.visible = false; banner.mesh.position.y = .17; badge.add(banner.mesh); G.add(badge); let badgeT = -1;

// ── 상태 ──
const S = { i: 0, state: 'load', c: fromVertex(2, 1), shots: 0, picked: -1, fill: [2, 2], cleared: false, line: '' };
const st = () => STAGES[S.i];
let speech = [], speechT = 0, target = null, obstacles = null, flight = null, drag = null, pets = [], token = 0;

function say(lines, clip) { speech = [].concat(lines); speechT = 0; nextLine(); if (clip && tic) tic.play(clip, { then: () => tic.play('idle') }); }
function nextLine() { S.line = speech.shift() || S.line; speechT = Math.max(2.8, S.line.length * .11); sound.play('hoot', { at: tic?.root }); $('#line').textContent = S.line;
  bubble.draw((g, w, h) => { parch(g, 14, 44, w - 28, h - 104, { seed: 11 }); g.beginPath(); g.moveTo(w * .46, h - 66); g.lineTo(w * .54, h - 66); g.lineTo(w * .50, h - 10); g.fillStyle = INK.paper2; g.fill(); ribbon(g, 150, 46, 170, 66, '틱', INK.teal); const size = 62, ls = wrap(g, S.line, size, w - 120); ls.forEach((l, i) => drawText(g, l, w / 2, (h - 60) / 2 + 34 + (i - (ls.length - 1) / 2) * size * 1.3, size, INK.ink, undefined, 'center')); }); }

const goals = s => [s.mode === 'pick' ? '표적에 떨어지는 식 고르기' : `x=${s.target}에 떨어뜨리기`, ...(s.walls || []).map(w => `x=${w.x}에서 높이 ${w.h} 넘기`), ...(s.ceiling ? [`높이 ${s.ceiling}보다 낮게 날기`] : []), ...(s.ring ? [`고리 (${s.ring.x}, ${s.ring.y}) 지나기`] : [])];
const eq = () => { const s = st(); return s.mode === 'fill' ? `y = ${M}(x${M}${S.fill[0]})²+${S.fill[1]}` : s.mode === 'pick' && S.picked < 0 ? 'y = ?' : s.mode === 'pick' ? `y = ${M}x²+${s.options[S.picked]}x` : vertexForm(S.c); };
function paint() {
  const s = st(), drag_ = s.mode === 'drag', aim = S.state === 'aim', gl = goals(s);
  left.draw((g, w, h) => { drawText(g, `퀘스트 ${S.i + 1}`, w / 2, 52, 46, INK.soft, undefined, 'center'); const k = fit(g, s.name, 104, w - 40, 'title'); drawText(g, s.name, w / 2, 138, k, INK.ink, 'title', 'center'); rule(g, 50, 214, w - 100); gl.forEach((t, i) => { const y = 290 + i * 92; check(g, 58, y, 58, S.cleared); drawText(g, t, 106, y + 2, fit(g, t, 46, w - 130), INK.ink); }); if (S.cleared) for (let i = 0; i < 3; i++) star(g, w / 2 + (i - 1) * 150, h - 130, 62, i < (save.best[S.i] || 0)); else drawText(g, S.shots ? `${S.shots}발 쐈어` : '아직 안 쐈어', w / 2, h - 110, 46, INK.soft, undefined, 'center'); });
  right.draw((g, w, h) => { if (S.cleared) { drawText(g, '배운 주문', w / 2, 52, 46, INK.soft, undefined, 'center'); wrap(g, s.learn, 60, w - 60).forEach((l, i) => drawText(g, l, w / 2, 170 + i * 82, 60, INK.ink, undefined, 'center')); rule(g, 50, h - 300, w - 100); drawText(g, eq(), w / 2, h - 190, fit(g, eq(), 74, w - 40), INK.red, undefined, 'center'); return; }
    drawText(g, drag_ ? '지금의 주문' : s.mode === 'pick' ? '주문 고르기' : '빈칸 채우기', w / 2, 52, 46, INK.soft, undefined, 'center');
    if (drag_) { drawText(g, '꼭짓점', w / 2, 190, 54, INK.ink, undefined, 'center'); drawText(g, `(${S.c.p}, ${S.c.q})`, w / 2, 288, 100, INK.red, undefined, 'center'); rule(g, 50, 390, w - 100); drawText(g, '풀어 쓰면', w / 2, 462, 46, INK.soft, undefined, 'center'); const x = expanded(S.c); drawText(g, x, w / 2, 566, fit(g, x, 76, w - 30), INK.ink, undefined, 'center'); drawText(g, `x=0과 x=${2 * S.c.p}에서 y=0`, w / 2, 700, 46, INK.soft, undefined, 'center'); }
    if (s.mode === 'fill') { const e = `y = ${M}(x${M}□)²+□`; drawText(g, e, w / 2, 180, fit(g, e, 76, w - 30), INK.ink, undefined, 'center'); ['앞', '뒤'].forEach((n, i) => { const y = 486 + i * 295 - (i ? 0 : 0); drawText(g, `${n}의 □`, w / 2, y - 112, 46, INK.soft, undefined, 'center'); drawText(g, String(S.fill[i]), w / 2, y - 22, 96, INK.red, undefined, 'center'); }); } });
  scroll.draw((g, w, h) => { parch(g, 6, 10, w - 12, h - 20, { seed: 23, rag: 4 }); const t = eq(); drawText(g, t, w / 2, h / 2 + 2, fit(g, t, 128, w - 130), INK.ink, undefined, 'center'); });
  btn.fire.mesh.visible = !S.cleared; btn.next.mesh.visible = S.cleared && S.i < STAGES.length - 1; btn.fire.set({ enabled: aim && !(s.mode === 'pick' && S.picked < 0) }); btn.prev.set({ enabled: S.i > 0 && S.state !== 'flight' }); btn.skip.set({ enabled: S.i < unlocked() && S.state !== 'flight' });
  [0, 1, 2].forEach(i => { btn['pick' + i].mesh.visible = s.mode === 'pick' && !S.cleared; btn['pick' + i].set({ kind: S.picked === i ? 'picked' : 'card', enabled: aim }); }); for (const n of ['pm', 'pp', 'qm', 'qp']) { btn[n].mesh.visible = s.mode === 'fill' && !S.cleared; btn[n].set({ enabled: aim }); }
  wrist.draw((g, w, h) => { parch(g, 6, 6, w - 12, h - 12, { seed: 31, rag: 4 }); drawText(g, eq(), w / 2, h / 2 + 2, fit(g, eq(), 96, w - 70), INK.ink, undefined, 'center'); });
  // 화면용 퀘스트 창
  const el = (q, v) => { const e = $(q); if (e.textContent !== v) e.textContent = v; }; el('#qn', `퀘스트 ${S.i + 1}`); el('#qt', s.name); $('#qg').replaceChildren(...gl.map(x => { const li = document.createElement('li'); li.textContent = x; li.className = S.cleared ? 'ok' : ''; return li; })); el('#qs', S.cleared ? `별 ${save.best[S.i]}개 · ${s.learn}` : S.shots ? `${S.shots}발 쐈어` : '한 발에 맞히면 별 3개');
  $('#hfire').textContent = S.cleared ? (S.i < STAGES.length - 1 ? '다음 퀘스트' : '다시 하기') : '발사!'; $('#hfire').disabled = !S.cleared && !btn.fire.enabled; $('#hprev').disabled = !btn.prev.enabled; $('#hskip').disabled = !btn.skip.enabled;
  const ex = $('#extra'); ex.hidden = S.cleared || drag_; if (!ex.hidden) { const key = `${S.i}|${S.picked}|${S.fill}|${aim}`; if (ex.dataset.k !== key) { ex.dataset.k = key; ex.replaceChildren(...(s.mode === 'pick' ? s.options.map((k, i) => { const b = document.createElement('button'); b.className = 'card'; b.textContent = `y = ${M}x²+${k}x`; b.setAttribute('aria-pressed', S.picked === i); b.disabled = !aim; b.onclick = () => choose(i); return b; }) : ['앞의 □', '뒤의 □'].flatMap((n, i) => { const d = document.createElement('span'); d.className = 'dial'; d.append(n + ' '); for (const [t, v] of [[M, -.5], [null], ['+', .5]]) { if (t === null) { const o = document.createElement('b'); o.textContent = S.fill[i]; d.append(o); } else { const b = document.createElement('button'); b.textContent = t; b.setAttribute('aria-label', `${n} ${v < 0 ? '줄이기' : '늘리기'}`); b.disabled = !aim; b.onclick = () => dial(i, v); d.append(b); } } return [d]; }))); } }
}
function refresh() {
  const s = st(), f = curveFn(S.c), show = S.state === 'aim' && s.preview && !S.cleared; if (show) preview.curve(S.c, .62, landing(S.c), f, .16); else preview.clear();
  if (handle) { handle.visible = s.mode === 'drag' && !S.cleared; handle.position.set(S.c.p * U, S.c.q * U, .03); }
  if (S.state === 'aim' && !S.cleared) aimAt = s.mode === 'pick' && S.picked < 0 ? .5 : Math.atan(Math.max(.05, f.slope(0)));
  const lv = S.cleared ? 0 : hintLevel(S.shots), a = answerCurve(s), line = (d, n, fn) => { for (let i = 0; i < n; i++) { d.o.position.set(...fn(i / (n - 1))); d.o.updateMatrix(); d.m.setMatrixAt(i, d.o.matrix); } d.m.count = n; d.m.instanceMatrix.needsUpdate = true; };
  lv >= 1 ? line(axis, 36, t => [a.p * U, t * 4.4 * U, -.16]) : axis.clear(); lv >= 2 ? line(level, 44, t => [t * 4.6 * U, a.q * U, -.16]) : level.clear(); lv >= 3 ? ghost.curve(a, .62, landing(a), curveFn(a), .2) : ghost.clear();
  paint();
}
let aimAt = .7;
function setVertex(p, q) { p = clamp(snap(p), .5, 2.5); q = clamp(snap(q), .5, 4); if (p === S.c.p && q === S.c.q) return false; S.c = fromVertex(p, q); sound.play('tick', { at: handle, rate: .92 + q * .05 }); refresh(); return true; }
function choose(i) { S.picked = i; const k = st().options[i]; S.c = { p: k / 2, q: k * k / 4, a: -1 }; refresh(); }
function dial(i, d) { S.fill[i] = clamp(S.fill[i] + d, i ? .5 : .5, 4); S.c = { p: S.fill[0], q: S.fill[1], a: -1 }; refresh(); }

// ── 스테이지 ──
async function go(i) {
  i = clamp(i, 0, STAGES.length - 1); const my = ++token; S.i = i; S.state = 'load'; S.shots = 0; S.cleared = false; badgeT = -1; badge.visible = false; S.picked = -1; S.fill = [2, 2]; S.c = st().mode === 'fill' ? { p: 2, q: 2, a: -1 } : fromVertex(i ? 1 : 1, 1.5); flight = null; drag = null; trail.clear(); old.forEach(o => o.clear()); if (ball) ball.visible = false;
  if (target) { if (target.freed) settle(target); else { actors.delete(target.a); target.group.removeFromParent(); } target = null; } obstacles?.removeFromParent(); refresh();
  const s = st(), [obs, a] = await Promise.all([buildObstacles(s), actor(s.creature)]); if (my !== token) return; obstacles = obs; G.add(obs);
  const size = a.info.size, k = Math.min(.85, .20 / size[0], .27 / size[1], .23 / size[2]), group = new THREE.Group(), shell = new Shell(shellSrc); a.freeze('wake').stone(1); a.root.scale.setScalar(k); a.root.position.y = .045; a.root.rotation.y = -.35; shell.root.rotation.y = -.2; group.add(a.root, shell.root); group.position.set(s.target * U, 0, 0); G.add(group); actors.add(a); target = { a, group, shell, k, freed: false, t: 0 };
  S.state = 'aim'; refresh(); sound.play('page', { at: stand }); if (i) sound.play('quest'); say(s.say, i ? 'point' : null);
}
function fire() {
  if (S.state !== 'aim' || S.cleared || (st().mode === 'pick' && S.picked < 0)) return; const r = judge(st(), S.c);
  if (r.type === 'origin') { say(missLine(st(), r), 'surprise'); sound.play('miss'); return; }    // 발사 전이라 한 발로 세지 않는다
  S.shots++; S.state = 'flight'; drag = null; for (let i = 2; i > 0; i--) { old[i].m.instanceMatrix.copy(old[i - 1].m.instanceMatrix); old[i].m.instanceMatrix.needsUpdate = true; old[i].m.count = old[i - 1].m.count; } old[0].m.instanceMatrix.copy(trail.m.instanceMatrix); old[0].m.instanceMatrix.needsUpdate = true; old[0].m.count = trail.m.count; trail.clear();
  const half = Math.sqrt(2 * S.c.q * U / 9.8) * 1.25; flight = { c: S.c, f: curveFn(S.c), r, x: 0, vx: S.c.p / half, wait: .30, passed: false, fell: null }; refresh();
}
function muzzle() { const a = Math.atan(flight.f.slope(0)); sparks.emit(Math.cos(a) * .3, Math.sin(a) * .3, 0, 16, ['#ffc637', '#ff8a1f', '#fff0a8'], 1.3); cannon.play('fire', { fade: 0 }); sound.play('fire', { at: cannon.root }); sound.play('whoosh', { at: cannon.root, delay: .12, rate: .9 + Math.random() * .15 }); pulse(.9, 90); ball.visible = true; }
function fly(dt) {
  const F = flight; if (F.wait > 0) { F.wait -= dt; if (F.wait <= 0) muzzle(); return; }
  if (F.fell) { F.fell.t += dt; const b = F.fell; b.vy -= 9.8 * dt; ball.position.x += b.vx * dt; ball.position.y = Math.max(.045, ball.position.y + b.vy * dt); if (b.t > .75) done(); return; }
  F.x = Math.min(F.x + F.vx * dt, F.r.x); const y = F.f(F.x); ball.position.set(F.x * U, Math.max(y * U, .0), 0); ball.rotation.z -= dt * 9; ball.visible = F.x * U > .16; trail.curve(F.c, .5, F.x, F.f, .11);
  const s = st(); if (s.ring && !F.passed && F.x >= s.ring.x) { F.passed = true; if (Math.abs(F.f(s.ring.x) - s.ring.y) < .03) { sound.play('ring', { at: ball }); sparks.emit(s.ring.x * U, s.ring.y * U, 0, 14, ['#ffc637', '#fff0a8'], .8); } }
  if (F.x >= F.r.x - 1e-9) { const x = F.x * U; if (F.r.type === 'hit') return win(); if (F.r.type === 'wall' || F.r.type === 'ceiling') { sound.play(F.r.type === 'wall' ? 'stone' : 'spike', { at: ball }); sparks.emit(x, y * U, .05, 14, ['#ebd0a0', '#a9794a', '#d9b47c'], 1); F.fell = { t: 0, vy: F.r.type === 'wall' ? .4 : -.4, vx: F.r.type === 'wall' ? -.7 : .1 }; } else { sound.play('sand', { at: ball }); sparks.emit(x, .02, 0, 18, ['#d9b47c', '#ebd0a0'], .9); F.fell = { t: .35, vy: 0, vx: 0 }; } pulse(.5, 60); }
}
function done() { const r = flight.r; flight = null; ball.visible = false; S.state = 'aim'; const lv = hintLevel(S.shots), ls = [missLine(st(), r)]; if (lv > hintLevel(S.shots - 1)) ls.push(hintLine(st(), lv)); sound.play('miss', { delay: .15 }); say(ls, r.type === 'ceiling' || r.type === 'wall' ? 'surprise' : 'point'); refresh(); }
function win() {
  flight = null; ball.visible = false; S.state = 'won'; S.cleared = true; const n = stars(S.shots), first = !save.best[S.i]; save.best[S.i] = Math.max(save.best[S.i] || 0, n); store();
  const T = target; T.freed = true; T.t = 0; T.shell.burst(); sound.play('shell', { at: T.group }); sound.play('wake', { at: T.group, delay: .22 }); sound.duck(5); sound.play('clear', { delay: 1.15 }); party(n); pulse(1, 160); sparks.emit(T.group.position.x, .18, 0, 40, ['#4da8ff', '#f4f8ff', '#ffc637'], 1.5); T.a.play('wake', { fade: 0, then: () => T.a.play('happy', { then: () => T.a.play('idle') }) });
  const last = S.i === STAGES.length - 1; say([n === 3 ? '봤지? 나는 한 번에 맞힐 줄 알았어.' : n === 2 ? '맞혔어! 앞에 쏜 게 다 힌트였네.' : '끝까지 해냈구나. 그게 제일 어려운 거야.', `기억해! ${st().learn}.`, ...(last ? [first ? '좌표 사막의 친구들이 모두 깨어났어!' : '친구들이 반가워하네!', '다음엔 멈춘 시계를 깨우러 가자.'] : [])], 'cheer'); refresh();
}
// 퀘스트 완료 깃발과 별
function party(n) { badge.visible = true; badgeT = 0; badge.userData.n = n; banner.draw((g, w, h) => ribbon(g, w / 2, h / 2 - 14, w * .74, h * .62, '퀘스트 완료!', INK.red)); badge.children.slice(1).forEach(c => c.removeFromParent()); for (let i = 0; i < 3; i++) { const o = starSrc.clone(true); o.position.set((i - 1) * .34, -.16 + (i === 1 ? .045 : 0), .03); o.scale.setScalar(.001); o.userData.on = i < n; if (i >= n) o.traverse(m => { if (m.isMesh) { m.material = new THREE.MeshStandardMaterial({ color: 0x5b5470, flatShading: true }); } }); badge.add(o); } sound.setLevel(progress()); desert?.userData.wake(wakeLevel()); }
function partyTick(dt) { if (badgeT < 0) return; const p = badgeT; badgeT += dt; const t = badgeT, e = x => { x = clamp(x, 0, 1); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2; }, out = clamp((t - 5.2) / .4, 0, 1); badge.scale.setScalar(Math.max(.001, e((t - .9) / .4) * (1 - out))); badge.children.slice(1).forEach((o, i) => { const s = 1.35 + i * .32; if (o.userData.on && p < s && t >= s) { sound.play('star' + (i + 1)); const q = o.getWorldPosition(V3()); G.worldToLocal(q); sparks.emit(q.x, q.y, q.z, 12, ['#ffd566', '#fff0a8'], .8); } o.scale.setScalar(Math.max(.001, e((t - s) / .35) * 2.6)); o.rotation.y = (1 - clamp((t - s) / .5, 0, 1)) * 5; }); if (out >= 1) { badgeT = -1; badge.visible = false; } }
const progress = () => Object.keys(save.best).length / STAGES.length, wakeLevel = () => .35 + .65 * progress();
// 깨어난 생물은 방에 남아 돌아다닌다
function settle(T) { actors.delete(T.a); T.group.removeFromParent(); if (!pets.some(p => p.a.id === T.a.id)) addPet(T.a); }
function addPet(a) { a.stone(0); a.root.scale.setScalar(1); a.root.position.set(-.75 + Math.random() * 2, 0, .27 + Math.random() * .16); a.root.rotation.y = 0; board.add(a.root); a.play('idle', { fade: 0 }); actors.add(a); pets.push({ a, wait: 1 + Math.random() * 4, to: null }); }
function walkPets(dt) {
  for (const p of pets) { const r = p.a.root, v = p.a.info.walkSpeed || ({ B10_spring_lizard: .09, F02_bronze_turtle: .03, G01_book_moth: .16 })[p.a.id] || 0;
    if (p.to === null) { p.wait -= dt; let want = 0, d = want - r.rotation.y; r.rotation.y += clamp(Math.atan2(Math.sin(d), Math.cos(d)), -2 * dt, 2 * dt); if (p.wait <= 0) { if (v && Math.random() < .75 && p.a.has('walk')) { p.to = clamp(r.position.x + (Math.random() < .5 ? -1 : 1) * (.3 + Math.random() * .7), -.85, 1.3); p.a.play('walk', { speed: 1 }); } else { const c = ['happy', 'sing', 'nibble', 'wave'].filter(n => p.a.has(n)), n = c[Math.floor(Math.random() * c.length)]; p.a.play(n, { then: () => p.a.play('idle') }); if (p.a.info.clips[n].loop) setTimeout(() => p.to === null && p.a.play('idle'), 3000); p.wait = 4 + Math.random() * 5; } } }
    else { const dx = p.to - r.position.x, want = Math.sign(dx) * Math.PI / 2, d = want - r.rotation.y, turn = Math.atan2(Math.sin(d), Math.cos(d)); r.rotation.y += clamp(turn, -5 * dt, 5 * dt); if (Math.abs(turn) < .5) r.position.x += Math.sign(dx) * Math.min(Math.abs(dx), v * dt); if (Math.abs(dx) < .01) { p.to = null; p.wait = 2 + Math.random() * 4; p.a.play('idle', { fade: .25 }); } } }
}

// ── 가리키기: 마우스, 컨트롤러, 손이 모두 같은 길로 들어온다 ──
const ray = new THREE.Raycaster(), plane = new THREE.Plane(), tmp = V3(), hitBall = new THREE.Mesh(new THREE.SphereGeometry(.085, 8, 6), new THREE.MeshBasicMaterial({ visible: false }));
function pointed() { const bs = Object.values(btn).filter(b => b.mesh.visible).map(b => b.hit), list = handle?.visible && S.state === 'aim' ? [...bs, hitBall] : bs, h = ray.intersectObjects(list, false)[0]; return h ? { h, b: h.object.userData.button, grab: h.object === hitBall } : null; }
function onGraph(near) { const o = near || (G.updateWorldMatrix(true, false), plane.setFromNormalAndCoplanarPoint(V3(0, 0, 1).transformDirection(G.matrixWorld), G.getWorldPosition(V3())), ray.ray.intersectPlane(plane, tmp)); return o ? G.worldToLocal(o.clone()).divideScalar(U) : null; }
function press(src, near) {
  sound.unlock(); if (near && handle?.visible && S.state === 'aim' && near.distanceTo(handle.getWorldPosition(V3())) < .13 * board.scale.x) { drag = { src, near: true }; pulse(.4, 30, src); sound.play('grab', { at: handle }); return true; }
  const p = pointed(); if (!p) return false; if (p.grab) { drag = { src, near: false }; pulse(.4, 30, src); sound.play('grab', { at: handle }); return true; } if (p.b?.enabled) { p.b.push = 1; sound.play('click', { at: p.h.point }); pulse(.3, 25, src); p.b.onClick(); return true; } return false;
}
function move(src, near) { if (!drag || drag.src !== src) return; const g = onGraph(drag.near ? near : null); if (g && setVertex(g.x, g.y)) pulse(.25, 14, src); }
function release(src) { if (drag?.src === src) drag = null; }
let hovered = new Set(); function hover(set) { for (const b of hovered) if (!set.has(b)) b.set({ hover: false }); for (const b of set) b.set({ hover: true }); hovered = set; }

// 화면(마우스, 터치)
const mouse = new THREE.Vector2(), cv = renderer.domElement; const aimMouse = e => { const r = cv.getBoundingClientRect(); mouse.set((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2); ray.setFromCamera(mouse, camera); };
cv.addEventListener('pointerdown', e => { if (renderer.xr.isPresenting) return; aimMouse(e); if (press('mouse')) cv.setPointerCapture(e.pointerId); }); cv.addEventListener('pointermove', e => { if (renderer.xr.isPresenting) return; aimMouse(e); move('mouse'); const p = pointed(); hover(new Set(p?.b ? [p.b] : [])); cv.style.cursor = drag ? 'grabbing' : p ? 'pointer' : ''; }); addEventListener('pointerup', () => release('mouse'));
addEventListener('keydown', e => { if (e.target.closest?.('button,a')) return; if (e.code === 'Space') { e.preventDefault(); S.cleared ? (S.i < STAGES.length - 1 && go(S.i + 1)) : fire(); } const k = { ArrowLeft: [-.5, 0], ArrowRight: [.5, 0], ArrowUp: [0, .5], ArrowDown: [0, -.5] }[e.key]; if (k && st().mode === 'drag' && S.state === 'aim') { e.preventDefault(); setVertex(S.c.p + k[0], S.c.q + k[1]); } });

// 퀘스트 컨트롤러와 손
const ctr = [0, 1].map(i => { const c = renderer.xr.getController(i), grip = renderer.xr.getControllerGrip(i), joints = renderer.xr.getHand(i), held = new Hand(), free = new Hand(); grip.add(held.root); joints.add(free.root); scene.add(grip, joints); const line = new THREE.Mesh(new THREE.CylinderGeometry(.0012, .003, 1, 5).rotateX(Math.PI / 2).translate(0, 0, -.5), new THREE.MeshBasicMaterial({ color: 0xffe9c4, transparent: true, opacity: .75 })), dot = new THREE.Mesh(new THREE.IcosahedronGeometry(.011, 0), new THREE.MeshBasicMaterial({ color: 0xffc637 })); line.visible = dot.visible = false; c.add(line); scene.add(c, dot); const o = { c, grip, joints, held, free, line, dot, i, src: null, was: {} };
  c.addEventListener('connected', e => { o.src = e.data; const side = e.data.handedness === 'left' ? 'left' : 'right', h = !!e.data.hand; held.root.visible = free.root.visible = false; (h ? free : held).load(side); if (side === 'left') { grip.add(wrist.mesh); wrist.mesh.visible = !h; } }); c.addEventListener('disconnected', () => { o.src = null; line.visible = dot.visible = held.root.visible = free.root.visible = false; }); c.addEventListener('selectstart', () => { aimCtr(o); press(o, c.getWorldPosition(V3())); }); c.addEventListener('selectend', () => release(o)); return o; });
wrist.mesh.position.set(-.064, .150, .006); wrist.mesh.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(V3(0, -1, 0), V3(0, 0, 1), V3(-1, 0, 0))); wrist.mesh.material.side = THREE.FrontSide;
function aimCtr(o) { o.c.updateWorldMatrix(true, false); ray.ray.origin.setFromMatrixPosition(o.c.matrixWorld); ray.ray.direction.set(0, 0, -1).transformDirection(o.c.matrixWorld); ray.near = 0; ray.far = 12; }
function pulse(v, ms, src) { if (!renderer.xr.isPresenting) return; for (const o of ctr) if (!src || src === o) o.src?.gamepad?.hapticActuators?.[0]?.pulse?.(v, ms); }
function pollXR(dt) {
  const hs = new Set(); for (const o of ctr) { if (!o.src) continue; const gp = o.src.gamepad; if (o.src.hand) o.free.track(o.joints); else o.held.hold(gp?.buttons[0]?.value || 0, gp?.buttons[1]?.value || 0, dt); aimCtr(o); if (drag?.src === o) move(o, o.c.getWorldPosition(V3())); const p = pointed(); if (p?.b) hs.add(p.b); const d = drag?.src === o && !drag.near ? ray.ray.origin.distanceTo(handle.getWorldPosition(V3())) : p ? p.h.distance : 2.2; o.line.visible = true; o.line.scale.z = d; o.dot.visible = !!p || drag?.src === o; if (p) o.dot.position.copy(p.h.point);  else if (drag) handle.getWorldPosition(o.dot.position);
    const g = o.src.gamepad; if (!g) continue; const right = o.src.handedness === 'right', b = k => !!g.buttons[k]?.pressed, edge = (k, f) => { const n = b(k); if (n && !o.was[k]) f(); o.was[k] = n; };
    edge(4, () => right ? (sound.unlock(), S.cleared ? btn.next.mesh.visible && go(S.i + 1) : fire()) : place(true)); edge(5, () => place(true)); const y = g.axes[3] || 0; if (!right && Math.abs(y) > .5) { save.scale = clamp(save.scale - y * dt * .35, .55, 1.1); board.scale.setScalar(save.scale); store(); } }
  hover(hs);
}
// 판을 내 앞에 놓는다. 벽을 알아냈으면 벽에 문을 붙이고, 벽에 파묻히지 않게 당긴다
let placed = false, wallT = 0, fwd = V3(0, 0, -1), head = V3();
function place(force) { if (placed && !force) return; const c = renderer.xr.getCamera(); c.getWorldPosition(head); c.getWorldDirection(fwd); if (Math.hypot(fwd.x, fwd.z) < .1) return; fwd.y = 0; fwd.normalize(); board.position.copy(head).addScaledVector(fwd, 1.85 * save.scale / .9).setY(0); board.rotation.y = Math.atan2(-fwd.x, -fwd.z); board.scale.setScalar(save.scale); const side = V3(-fwd.z, 0, fwd.x); portal.position.copy(board.position).addScaledVector(fwd, .95).addScaledVector(side, -1.55); portal.rotation.y = board.rotation.y; placed = true; wallT = 4; if (force) sound.play('page'); sound.moveWind(portal); }
function findWall(frame, dt) {
  if (wallT <= 0 || !frame?.detectedPlanes?.size) return; wallT -= dt; const ref = renderer.xr.getReferenceSpace(); let best = null;
  for (const pl of frame.detectedPlanes) { if (pl.orientation !== 'vertical') continue; const ps = frame.getPose(pl.planeSpace, ref); if (!ps) continue; const m = new THREE.Matrix4().fromArray(ps.transform.matrix), n = V3(0, 1, 0).transformDirection(m), o = V3().setFromMatrixPosition(m), k = n.dot(fwd); if (Math.abs(k) < .6) continue; const d = o.clone().sub(head).dot(n) / k; if (d < .8 || d > 6) continue; const q = head.clone().addScaledVector(fwd, d), l = q.clone().applyMatrix4(m.clone().invert()); let x0 = 9, x1 = -9; for (const v of pl.polygon) { x0 = Math.min(x0, v.x); x1 = Math.max(x1, v.x); } if (l.x < x0 + .4 || l.x > x1 - .4) continue; if (!best || d < best.d) { const nn = k > 0 ? n.clone().negate() : n.clone(), al = V3(nn.z, 0, -nn.x); let a0 = 9, a1 = -9; for (const v of pl.polygon) { const w = V3(v.x, v.y, v.z).applyMatrix4(m).sub(q).dot(al); a0 = Math.min(a0, w); a1 = Math.max(a1, w); } best = { d, q, n: nn, x0: a0, x1: a1 }; } }
  if (!best) return; const al = V3(best.n.z, 0, -best.n.x), want = clamp(-1.55, best.x0 + .75, best.x1 - .75); portal.position.copy(best.q).setY(0).addScaledVector(best.n, .012).addScaledVector(al, want); sound.moveWind(portal); portal.rotation.y = Math.atan2(best.n.x, best.n.z); const max = best.d - .42, now = board.position.clone().sub(head).setY(0).length(); if (now > max && max > 1) board.position.copy(head).addScaledVector(fwd, max).setY(0); wallT = 0;
}

// ── 시작 ──
let opening = -1; function open() { portal.visible = true; opening = 0; sound.play('door', { at: portal }); sound.play('flap', { at: portal, delay: 1.3 }); gate.play('turn'); tic.play('fly', { fade: 0 }); sound.setLevel(progress()); sound.startMusic(portal); }
function begin() { $('#start').hidden = true; $('#hud').hidden = renderer.xr.isPresenting; open(); go(Math.min(unlocked(), STAGES.length - 1)).then(() => { if (!save.best[0]) say(['쉿. 이 방, 시간이 흐르고 있어. 네가 한 거야?', '저 돌 안에 친구가 굳어 있어. 포탄으로 깨워 줘!', st().say]); }); }
async function startXR() {
  sound.unlock(); const b = $('#xr'); b.disabled = true; $('#msg').textContent = '';
  try { const s = await navigator.xr.requestSession('immersive-ar', { requiredFeatures: ['local-floor'], optionalFeatures: ['plane-detection', 'hand-tracking'] }); await renderer.xr.setSession(s); renderer.xr.setFoveation(.6); room.visible = false; mask.visible = true; placed = false; s.addEventListener('end', () => { room.visible = true; mask.visible = false; desktop(); wrist.mesh.visible = false; $('#start').hidden = false; $('#hud').hidden = true; b.disabled = false; }); begin(); }
  catch (e) { b.disabled = false; $('#msg').textContent = e.name === 'NotAllowedError' ? '공간 사용을 허용해야 시작할 수 있어요. 다시 눌러 주세요.' : `MR을 시작하지 못했어요. 퀘스트 브라우저를 업데이트한 뒤 다시 해 보세요. (${e.name})`; }
}
const DOORX = -3.0, mask = wallWithDoor(false, -7, 7, 4.5); mask.visible = false; portal.add(mask);
function desktop() { board.position.set(0, 0, 0); board.rotation.set(0, 0, 0); board.scale.setScalar(1); portal.position.set(DOORX, 0, -1.35); portal.rotation.y = 0; resize(); }
function resize() { const w = innerWidth, h = innerHeight; if (!renderer.xr.isPresenting) renderer.setSize(w, h); camera.aspect = w / h; const need = 4.9 / camera.aspect, t = Math.max(3.25, need); camera.position.set(-.05, 1.55, t / (2 * Math.tan(camera.fov * Math.PI / 360)) + .30); camera.lookAt(-.05, w / h > 1 ? .93 : .8, 0); camera.updateProjectionMatrix(); }
addEventListener('resize', resize);

const ticHome = V3(-1.60, .985, .26); let time = 0, last = 0;
function tick(dt, frame) {
  time += dt; if (renderer.xr.isPresenting) { if (!placed) place(); findWall(frame, dt); pollXR(dt); }
  for (const a of actors) a.update(dt); if (flight) fly(dt); sparks.update(dt); partyTick(dt); for (const k in btn) btn[k].update(dt); desert?.userData.float(time); bubble.mesh.visible = false;
  if (pitch) { const r = -aimAt; pitch.rotation.x += (r - pitch.rotation.x) * Math.min(1, dt * 12); }
  if (handle) { handle.rotation.y += dt * 1.2; const k = drag ? 1.45 : 1.15 + .12 * Math.sin(time * 4); handle.scale.setScalar(k * 1.35); hitBall.position.copy(handle.position); }
  if (target) { target.shell.update(dt); if (target.freed) { target.t += dt; const k = clamp(target.t / .8, 0, 1); target.a.stone(1 - k); const sc = target.k + (Math.min(1, .30 / target.a.info.size[2]) - target.k) * k; target.a.root.scale.setScalar(sc); target.a.root.position.y = .045 * (1 - k); } else if (S.state === 'aim') target.group.rotation.z = Math.sin(time * 34) * .012 * Math.max(0, Math.sin(time * 1.3) - .86) * 7; }
  if (opening >= 0) { opening += dt; const k = clamp(opening / 1.1, 0, 1), e = 1 - (1 - k) ** 3; gate.root.scale.set(.6 + .4 * e, .6 + .4 * e, 1); board.updateWorldMatrix(true, false); const a = board.worldToLocal(portal.getWorldPosition(V3()).setY(1.1)), q = clamp((opening - .9) / 1.6, 0, 1), s = q * q * (3 - 2 * q); tic.root.position.lerpVectors(a, ticHome, s).y += Math.sin(s * Math.PI) * .45; tic.root.visible = opening > .9; tic.root.rotation.y = s < .95 ? -.9 : .38; if (q >= 1) { opening = -1; tic.root.rotation.y = .38; tic.play('idle'); } }
  if (tic) bubble.mesh.visible = renderer.xr.isPresenting && (opening < 0 && S.state !== 'load' || opening > 2.2); if (speechT > 0 && opening < 0) { speechT -= dt; if (speechT <= 0 && speech.length) nextLine(); }
  walkPets(dt); if (obstacles) { const r = obstacles.getObjectByName('ring'); if (r) r.rotation.x = Math.sin(time * 2) * .12; }
}
renderer.setAnimationLoop((ms, frame) => { const dt = Math.min(.05, (ms - last) / 1000 || 0); last = ms; if (!TEST || renderer.xr.isPresenting) tick(dt, frame); sound.listen(renderer.xr.isPresenting ? renderer.xr.getCamera() : camera); renderer.render(scene, camera); });

(async () => {
  desktop(); await loadFonts(); for (const k in btn) btn[k].paint(); paint(); sound.preload();
  try {
    await loadManifest(); const [c, h, b, t, g, s, grid, rm, dz, bk, sb] = await Promise.all([actor('R05_cannon'), load('A03_vertex_handle'), load('A04_cannonball'), actor('R01_tic_owl'), actor('A10_portal_frame'), load('A06_stone_shell'), buildGrid(), buildRoom(DOORX), buildDesert(), load('C12_record_book'), load('C17_star_badge')]);
    cannon = c; c.root.position.set(0, -BASE, 0); c.root.rotation.y = Math.PI / 2; G.add(c.root); actors.add(c); pitch = c.model.getObjectByName('pitch'); handle = h.scene.clone(true); handle.renderOrder = 3; G.add(handle, hitBall); ball = b.scene.clone(true); ball.visible = false; G.add(ball); tic = t; t.root.scale.setScalar(1.7); t.root.position.copy(ticHome); board.add(t.root); actors.add(t); gate = g; desert = dz; portal.add(g.root, dz); room.add(rm); G.add(grid); board.add(sandIsle()); const pc = perch(); pc.position.set(-1.60, 0, .26); pc.rotation.y = .42; board.add(pc); const book = bk.scene.clone(true); book.scale.setScalar(1.92); desk.add(book); starSrc = sb.scene; dz.userData.wake(wakeLevel()); portal.visible = true; if (save.mute) setMute(true); actors.add(g); shellSrc = s.scene;
    for (let i = 0; i < STAGES.length; i++) if (save.best[i]) actor(STAGES[i].creature).then(addPet);
    const ar = await navigator.xr?.isSessionSupported?.('immersive-ar').catch(() => false); $('#loading').hidden = true; $('#choices').hidden = false; $('#xr').hidden = !ar; $('#noxr').hidden = !!ar; $('#xr').onclick = startXR; $('#flat').onclick = () => { sound.unlock(); begin(); }; if (save.best[0]) $('#reset').hidden = false; $('#reset').onclick = () => { if (confirm('별과 깨어난 친구들을 모두 지우고 처음부터 할까요?')) { save.best = {}; store(); location.reload(); } };
    $('#hfire').onclick = () => { sound.unlock(); S.cleared ? go(S.i < STAGES.length - 1 ? S.i + 1 : S.i) : fire(); }; $('#hprev').onclick = () => go(S.i - 1); $('#hskip').onclick = () => go(S.i + 1); $('#hmute').onclick = () => setMute(!sound.isMuted());
    window.__game = { sound, ctr, desk, stand, S, go, fire, setVertex, choose, dial, tick, save, begin, board, portal, pets, THREE, btn, camera, G, get target() { return target; }, get flight() { return flight; }, get handle() { return handle; }, get speech() { return S.line; }, renderer, scene };
  } catch (e) { console.error(e); $('#loading').textContent = '게임을 불러오지 못했어요. 인터넷을 확인하고 새로고침해 주세요.'; }
})();
