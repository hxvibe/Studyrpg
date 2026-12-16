// 모델 불러오기, 배우(동작), 좌표판과 장애물
import * as THREE from 'three';
import { GLTFLoader } from '../vendor/GLTFLoader.js';
import { Panel, drawText } from './text.js';
import { facet, WOOD } from './env.js';
import { bakeParts, bakeStatic, paintMaterial } from './bake.js';
export const U = .5;            // 좌표 1칸의 길이(m)
export const BASE = .272;       // y=0 선의 높이. 대포의 회전축 높이와 같다
const loader = new GLTFLoader(), cache = new Map();
export const manifest = new Map();
export async function loadManifest() { for (const m of (await (await fetch('models/manifest.json')).json()).models) manifest.set(m.id, m); }
export function load(id) { if (!cache.has(id)) cache.set(id, loader.loadAsync(`models/${id}.glb`).then(g => (bakeParts(g.scene), g))); return cache.get(id); }

export class Actor {
  constructor(id, gltf) {
    this.id = id; this.info = manifest.get(id); this.root = new THREE.Group(); this.model = gltf.scene.clone(true); this.root.add(this.model); this.mixer = new THREE.AnimationMixer(this.model); this.clips = Object.fromEntries(gltf.animations.map(c => [c.name, c])); this.cur = null;
    this.mixer.addEventListener('finished', () => { const f = this.then; this.then = null; f?.(); });
  }
  has(n) { return !!this.clips[n]; }
  play(n, { fade = .18, then = null, speed = 1 } = {}) {
    const c = this.clips[n]; if (!c) { then?.(); return this; } const a = this.mixer.clipAction(c), loop = this.info.clips[n].loop; this.then = then;
    a.reset(); a.paused = false; a.enabled = true; a.setLoop(loop ? THREE.LoopRepeat : THREE.LoopOnce, loop ? Infinity : 1); a.clampWhenFinished = true; a.timeScale = speed; a.setEffectiveWeight(1); a.play(); if (this.cur && this.cur !== a) { if (fade) this.cur.crossFadeTo(a, fade, false); else this.cur.stop(); } this.cur = a; this.name = n; return this;
  }
  freeze(n) { this.play(n, { fade: 0 }); this.cur.paused = true; this.cur.time = 0; this.mixer.update(0); return this; }
  // 1이면 시간이 굳은 돌, 0이면 원래 색
  stone(k) { if (!this.mat) { this.mat = paintMaterial(); this.model.traverse(o => { if (o.isMesh && o.material.customProgramCacheKey?.() === 'paint') o.material = this.mat; }); } this.mat.userData.stone.value = k; }
  update(dt) { this.mixer.update(dt); }
}
export async function actor(id) { return new Actor(id, await load(id)); }

const flat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, flatShading: true, roughness: .9, ...o });
export const mats = { sand: flat(0xd9b47c), dark: flat(0xa9794a), light: flat(0xebd0a0), brass: flat(0xd09a3a, { roughness: .45 }), red: flat(0xd9483b) };
const glow = (c, o = 1) => new THREE.MeshBasicMaterial({ color: c, transparent: o < 1, opacity: o, depthWrite: o >= 1 });

// 점으로 그리는 궤적
export class Dots {
  constructor(n, r, color, opacity = 1) { this.m = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(r, 0), glow(color, opacity), n); this.m.count = 0; this.m.frustumCulled = false; this.n = n; this.o = new THREE.Object3D(); }
  curve(c, x0, x1, yf, gap = .13) { let i = 0, x = x0; while (x <= x1 + 1e-6 && i < this.n) { const s = yf.slope(x); this.o.position.set(x * U, yf(x) * U, 0); this.o.updateMatrix(); this.m.setMatrixAt(i++, this.o.matrix); x += Math.max(.008, gap / Math.sqrt(1 + s * s)); } this.m.count = i; this.m.instanceMatrix.needsUpdate = true; }
  clear() { this.m.count = 0; }
}
export const curveFn = c => { const f = x => c.a * (x - c.p) ** 2 + c.q; f.slope = x => 2 * c.a * (x - c.p); return f; };

export async function buildGrid() {   // 나무 틀에 끼운 석판. 톱니 장식이 네 모서리를 잡는다
  const g = new THREE.Group(), W = 5, H = 4.5, w = W * U, h = H * U;
  const s = new THREE.PlaneGeometry(w + .04, h + .04, 9, 8), slate = facet(s, [0x2a2740, 0x302c49, 0x262338, 0x353152].map(c => new THREE.Color(c)), 17, .05, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: .80, depthWrite: false })); slate.position.set(w / 2, h / 2, -.2); slate.renderOrder = -2; g.add(slate);
  const bar = (a, b, x, y, s) => { const m = facet(new THREE.BoxGeometry(a, b, .05, a > b ? 7 : 1, b > a ? 7 : 1, 1), WOOD, s, .012); m.position.set(x, y, -.2); g.add(m); }; bar(w + .16, .075, w / 2, h + .05, 3); bar(w + .16, .075, w / 2, -.05, 5); bar(.075, h + .1, -.05, h / 2, 7); bar(.075, h + .1, w + .05, h / 2, 9);
  const G = (r, n) => { const sh = new THREE.Shape(); for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, q = Math.PI * 2 / n; for (const [k, f] of [[.78, -.3], [1, -.18], [1, .18], [.78, .3]]) { const x = Math.cos(a + q * f) * r * k, y = Math.sin(a + q * f) * r * k; i || f > -.3 || k > .9 ? sh.lineTo(x, y) : sh.moveTo(x, y); } } return new THREE.ExtrudeGeometry(sh, { depth: .03, bevelEnabled: false }); };
  for (const [x, y] of [[-.05, -.05], [w + .05, -.05], [-.05, h + .05], [w + .05, h + .05]]) { const m = new THREE.Mesh(G(.085, 10), mats.brass), c = new THREE.Mesh(new THREE.CylinderGeometry(.034, .034, .05, 8).rotateX(Math.PI / 2), mats.dark); m.position.set(x, y, -.182); c.position.set(x, y, -.155); g.add(m, c); }
  const p = [], q = []; for (let x = 0; x <= W; x += .5) (x % 1 ? q : p).push(x * U, 0, -.17, x * U, h, -.17); for (let y = 0; y <= H; y += .5) (y % 1 ? q : p).push(0, y * U, -.17, w, y * U, -.17);
  for (const [a, o] of [[p, .5], [q, .17]]) { const l = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(a, 3)), new THREE.LineBasicMaterial({ color: 0xffd9a0, transparent: true, opacity: o, depthWrite: false })); l.renderOrder = -1; g.add(l); }
  const ax = glow(0xffd98f), X = new THREE.Mesh(new THREE.BoxGeometry(w, .009, .004), ax), Y = new THREE.Mesh(new THREE.BoxGeometry(.009, h, .004), ax); X.position.set(w / 2, 0, -.168); Y.position.set(0, h / 2, -.168); g.add(X, Y);
  for (let y = 1; y <= 4; y++) { const n = new Panel(.12, .12, 110).draw((c, a, b) => drawText(c, String(y), a / 2, b / 2, 84, '#ffe2a6', undefined, 'center')); n.mesh.position.set(.065, y * U + .052, -.16); g.add(n.mesh); } return bakeStatic(g);
}
export function buildLedge() {   // 표적과 벽이 서는 돌 선반. 앞면에 x 눈금을 새긴다
  const g = new THREE.Group(), x0 = .36, x1 = 2.48, d = .36, w = x1 - x0;
  const top = new THREE.Mesh(new THREE.BoxGeometry(w, .05, d), mats.light); top.position.set((x0 + x1) / 2, -.025, 0); g.add(top);
  const r = (() => { let s = 7; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
  for (let i = 0; i < 9; i++) { const s = w / 9, h = .07 + r() * .09, m = new THREE.Mesh(new THREE.CylinderGeometry(s * .62, s * .3, h, 6), i % 3 ? mats.sand : mats.dark); m.position.set(x0 + s * (i + .5), -.05 - h / 2, (r() - .5) * .08); m.rotation.y = r() * 3; m.scale.z = 1.5; g.add(m); }
  const face = new Panel(w, .085, 2000).draw((c, W, H) => { c.fillStyle = '#4b3524'; c.fillRect(0, 0, W, H); for (let x = 1; x <= 4.5; x += .5) { const X = (x * U - x0) / w * W; c.fillStyle = '#ffe0a8'; c.fillRect(X - 2, 0, 4, x % 1 ? 12 : 20); if (x % 1 === 0) drawText(c, String(x), X, H * .62, 52, '#ffe9c4', undefined, 'center'); } });
  face.mesh.position.set((x0 + x1) / 2, -.0425, d / 2 + .002); g.add(face.mesh); return bakeStatic(g);
}
export async function buildObstacles(s) {
  const g = new THREE.Group(), block = (await load('A05_wall_block')).scene;
  for (const w of s.walls || []) { for (let y = 0; y < w.h - 1e-6; y++) { const b = block.clone(true), k = Math.min(1, w.h - y); b.position.set(w.x * U, y * U, 0); b.rotation.y = Math.PI / 2; b.scale.set(.66, k * U / .5, 1); g.add(b); } }
  if (s.ceiling) { const y = s.ceiling * U, w = 4 * U, t = new THREE.Mesh(new THREE.BoxGeometry(w, .05, .24), mats.dark); t.position.set(.45 * U + w / 2, y + .125, 0); g.add(t); const n = 17, c = new THREE.InstancedMesh(new THREE.ConeGeometry(.04, .10, 4), mats.red, n * 2), o = new THREE.Object3D(); for (let i = 0; i < n * 2; i++) { o.position.set(.45 * U + w * ((i % n) + .5) / n, y + .05, i < n ? -.055 : .055); o.rotation.set(Math.PI, .78, 0); o.updateMatrix(); c.setMatrixAt(i, o.matrix); } g.add(c); }
  if (s.ring) { const r = new THREE.Mesh(new THREE.TorusGeometry(.12, .017, 6, 14), new THREE.MeshStandardMaterial({ color: 0xffc637, emissive: 0xffa51f, emissiveIntensity: .7, flatShading: true })); r.position.set(s.ring.x * U, s.ring.y * U, 0); r.rotation.y = 1.0; r.name = 'ring'; r.userData.live = true; g.add(r); }
  return bakeStatic(g);
}
// 돌 껍질을 조각으로 나눠 터뜨린다
export class Shell {
  constructor(src) {
    this.root = src.clone(true); this.parts = []; this.t = -1;
    this.root.traverse(m => { if (!m.isMesh) return; const g = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone(); m.geometry = g; const p = g.attributes.position, n = p.count, par = Array.from({ length: n }, (_, i) => i), find = i => { while (par[i] !== i) i = par[i] = par[par[i]]; return i; }, key = new Map(); for (let i = 0; i < n; i++) { const k = `${Math.round(p.getX(i) * 2e4)},${Math.round(p.getY(i) * 2e4)},${Math.round(p.getZ(i) * 2e4)}`; if (key.has(k)) par[find(i)] = find(key.get(k)); else key.set(k, i); } for (let i = 0; i < n; i += 3) { par[find(i + 1)] = find(i); par[find(i + 2)] = find(i); }
      const c = new Map(); for (let i = 0; i < n; i++) { const r = find(i); if (!c.has(r)) c.set(r, { s: new THREE.Vector3(), n: 0 }); const e = c.get(r); e.s.x += p.getX(i); e.s.y += p.getY(i); e.s.z += p.getZ(i); e.n++; }
      this.parts.push({ m, p, o: p.array.slice(), c: Array.from({ length: n }, (_, i) => { const e = c.get(find(i)); return [e.s.x / e.n, e.s.y / e.n, e.s.z / e.n]; }) }); });
  }
  burst() { this.t = 0; }
  update(dt) { if (this.t < 0) return false; this.t += dt; const t = this.t, k = Math.max(0, 1 - t / .95); for (const { p, o, c } of this.parts) { for (let i = 0; i < p.count; i++) { const [x, y, z] = c[i], l = Math.hypot(x, y - .19, z) || 1, r = 1.1 + (Math.abs(Math.sin(x * 91 + y * 57 + z * 33))) * .8, d = t * r; p.setXYZ(i, x + (o[3 * i] - x) * k + x / l * d, y + (o[3 * i + 1] - y) * k + (y - .19) / l * d + .6 * t - 2.6 * t * t, z + (o[3 * i + 2] - z) * k + z / l * d); } p.needsUpdate = true; } if (k <= 0) { this.root.removeFromParent(); this.t = -1; return false; } return true; }
}
export class Sparks {
  constructor(n = 60) { this.m = new THREE.InstancedMesh(new THREE.TetrahedronGeometry(.014), glow(0xffffff), n); this.m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(n * 3).fill(1), 3); this.p = []; this.o = new THREE.Object3D(); this.m.count = 0; this.m.frustumCulled = false; this.n = n; this.c = new THREE.Color(); }
  emit(x, y, z, k, colors, v = 1.1, g = 2.4) { for (let i = 0; i < k; i++) { const a = Math.random() * 6.28, b = Math.random() * 1.4; this.p.push({ x, y, z, vx: Math.cos(a) * Math.cos(b) * v * (.4 + Math.random()), vy: Math.sin(b) * v * (.5 + Math.random()), vz: Math.sin(a) * Math.cos(b) * v * .6, t: 0, d: .5 + Math.random() * .6, c: colors[i % colors.length], g }); } if (this.p.length > this.n) this.p.splice(0, this.p.length - this.n); }
  update(dt) { let i = 0; for (const q of this.p) { q.t += dt; q.vy -= q.g * dt; q.x += q.vx * dt; q.y += q.vy * dt; q.z += q.vz * dt; } this.p = this.p.filter(q => q.t < q.d); for (const q of this.p) { this.o.position.set(q.x, q.y, q.z); this.o.rotation.set(q.t * 9, q.t * 7, 0); this.o.scale.setScalar(1 - q.t / q.d); this.o.updateMatrix(); this.m.setMatrixAt(i, this.o.matrix); this.m.setColorAt(i++, this.c.set(q.c)); } this.m.count = i; this.m.instanceMatrix.needsUpdate = true; if (i) this.m.instanceColor.needsUpdate = true; }
}
