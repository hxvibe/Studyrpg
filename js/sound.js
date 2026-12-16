// 소리: 음악은 깨어난 친구가 늘수록 악기가 더해지고, 효과음은 실제 위치에서 들린다.
import * as THREE from 'three';
const FX = ['fire', 'whoosh', 'sand', 'stone', 'spike', 'shell', 'wake', 'clear', 'star1', 'star2', 'star3', 'ring', 'miss', 'quest', 'tick1', 'tick2', 'tick3', 'grab', 'click', 'page', 'door', 'hoot1', 'hoot2', 'hoot3', 'flap'];
const VOL = { fire: .9, whoosh: .35, sand: .7, stone: .8, spike: .7, shell: .8, wake: .75, clear: .7, star1: .6, star2: .6, star3: .6, ring: .6, miss: .5, quest: .55, tick1: .5, tick2: .5, tick3: .5, grab: .5, click: .6, page: .5, door: .8, hoot1: .5, hoot2: .5, hoot3: .5, flap: .4 };
let ac, master, fx, music, rev, buf = {}, stems = null, wind = null, started = false, muted = false, level = 0; const raw = {};
const get = n => raw[n] ||= fetch(`audio/${n}.mp3`).then(r => r.arrayBuffer());
export function preload() { FX.forEach(get); }
const decode = async n => buf[n] ||= await ac.decodeAudioData((await get(n)).slice(0));
export function unlock() {
  if (!ac) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return; ac = new C(); master = ac.createDynamicsCompressor(); master.threshold.value = -10; master.ratio.value = 5; rev = ac.createGain(); rev.gain.value = muted ? 0 : 1; master.connect(rev).connect(ac.destination); fx = ac.createGain(); music = ac.createGain(); music.gain.value = .0; fx.connect(master); music.connect(master); FX.forEach(n => decode(n).catch(() => { })); }
  if (ac.state === 'suspended') ac.resume();
}
export function mute(v = !muted) { muted = v; if (rev) rev.gain.setTargetAtTime(v ? 0 : 1, ac.currentTime, .05); return muted; }
export const isMuted = () => muted;
const V = new THREE.Vector3();
function panner(at) { const p = ac.createPanner(); p.panningModel = 'HRTF'; p.distanceModel = 'inverse'; p.refDistance = 1.6; p.rolloffFactor = .7; at.isObject3D ? at.getWorldPosition(V) : V.copy(at); p.positionX.value = V.x; p.positionY.value = V.y; p.positionZ.value = V.z; return p; }
export function play(n, { at = null, vol = 1, rate = 1, delay = 0 } = {}) {
  if (n === 'tick' || n === 'hoot') { n += 1 + Math.floor(Math.random() * 3); rate *= .97 + Math.random() * .06; } const b = buf[n]; if (!ac || !b || !b.duration) return;
  const s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.playbackRate.value = rate; g.gain.value = vol * (VOL[n] ?? .6); s.connect(g); if (at) g.connect(panner(at)).connect(fx); else g.connect(fx); s.start(ac.currentTime + delay); return s;
}
// 음악 세 겹과 바람. 앞뒤 여백(.12초)을 빼고 반복해 이음매가 없다.
export async function startMusic(windAt) {
  if (started || !ac) return; started = true; const PAD = .12, loop = async (n, dest, L) => { const b = await decode(n), s = ac.createBufferSource(), g = ac.createGain(); s.buffer = b; s.loop = true; s.loopStart = PAD; s.loopEnd = PAD + L; g.gain.value = 0; s.connect(g).connect(dest); return { s, g }; };
  const [a, b, c] = await Promise.all(['bgm_base', 'bgm_mid', 'bgm_lead'].map(n => loop(n, music, 48))); const t = ac.currentTime + .15; for (const x of [a, b, c]) x.s.start(t, PAD); stems = [a.g, b.g, c.g]; setLevel(level); music.gain.setTargetAtTime(.42, t, 1.6);
  const p = panner(windAt); p.connect(fx); wind = await loop('wind', p, 16); wind.s.start(0, PAD); wind.g.gain.setTargetAtTime(.30, ac.currentTime, 1.5); wind.p = p;
}
export function moveWind(at) { if (wind) { at.getWorldPosition(V); wind.p.positionX.value = V.x; wind.p.positionY.value = V.y + 1; wind.p.positionZ.value = V.z; } }
export function setLevel(k) { level = k; if (!stems) return; const t = ac.currentTime; [1, Math.min(1, k * 3 + .25), Math.max(0, Math.min(1, k * 2.4))].forEach((v, i) => stems[i].gain.setTargetAtTime(v, t, 2)); }
export function duck(sec = 3) { if (!stems) return; const t = ac.currentTime; music.gain.cancelScheduledValues(t); music.gain.setTargetAtTime(.10, t, .12); music.gain.setTargetAtTime(.42, t + sec, .9); }
const P = new THREE.Vector3(), F = new THREE.Vector3(), Uv = new THREE.Vector3(), Q = new THREE.Quaternion();
export function listen(cam) { if (!ac) return; cam.getWorldPosition(P); cam.getWorldQuaternion(Q); F.set(0, 0, -1).applyQuaternion(Q); Uv.set(0, 1, 0).applyQuaternion(Q); const l = ac.listener; if (l.positionX) { l.positionX.value = P.x; l.positionY.value = P.y; l.positionZ.value = P.z; l.forwardX.value = F.x; l.forwardY.value = F.y; l.forwardZ.value = F.z; l.upX.value = Uv.x; l.upY.value = Uv.y; l.upZ.value = Uv.z; } else { l.setPosition(P.x, P.y, P.z); l.setOrientation(F.x, F.y, F.z, Uv.x, Uv.y, Uv.z); } }
export const state = () => ({ ctx: ac?.state, loaded: Object.keys(buf).length, music: !!stems });
