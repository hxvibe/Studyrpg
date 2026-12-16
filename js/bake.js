// 색이 다른 조각들을 꼭짓점 색으로 바꿔 한 번에 그린다. 퀘스트에서 그리기 횟수를 크게 줄인다.
import * as THREE from 'three';
import { mergeGeometries } from '../vendor/utils/BufferGeometryUtils.js';
export function paintMaterial() {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .85, side: THREE.DoubleSide }); m.userData.stone = { value: 0 };
  m.onBeforeCompile = s => { s.uniforms.uStone = m.userData.stone; s.vertexShader = 'attribute float aGlow; varying float vGlow;\n' + s.vertexShader.replace('#include <color_vertex>', '#include <color_vertex>\n vGlow = aGlow;'); s.fragmentShader = 'uniform float uStone; varying float vGlow;\n' + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>\n float l = dot(diffuseColor.rgb, vec3(.3,.5,.2)); vec3 st = vec3(.12 + l * .42) * vec3(1., 1.02, 1.08); vec3 own = diffuseColor.rgb; diffuseColor.rgb = mix(own * mix(1., .28, vGlow), st, uStone);`).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += own * vGlow * (1. - uStone);'); };
  m.customProgramCacheKey = () => 'paint'; return m;
}
export const PAINT = paintMaterial();
const ok = o => o.isMesh && !o.isInstancedMesh && !o.isSkinnedMesh && o.material.isMeshStandardMaterial && !o.material.transparent && o.visible;
function painted(o, mat4) {
  const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(), m = o.material, n = g.attributes.position.count, c = new Float32Array(n * 3), gl = new Float32Array(n); if (m === PAINT || m.customProgramCacheKey?.() === 'paint') { if (mat4) g.applyMatrix4(mat4); return g; }
  const e = m.emissive.clone().multiplyScalar(m.emissiveIntensity), me = Math.max(e.r, e.g, e.b), mc = Math.max(m.color.r, m.color.g, m.color.b, 1e-4), k = me / mc, col = k > 1 ? e : m.color, v = g.attributes.color; for (let i = 0; i < n; i++) { c[3 * i] = col.r * (v ? v.getX(i) : 1); c[3 * i + 1] = col.g * (v ? v.getY(i) : 1); c[3 * i + 2] = col.b * (v ? v.getZ(i) : 1); gl[i] = Math.min(1, k); }
  if (m.flatShading || !g.attributes.normal) g.computeVertexNormals(); for (const a of Object.keys(g.attributes)) if (!['position', 'normal'].includes(a)) g.deleteAttribute(a); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.setAttribute('aGlow', new THREE.BufferAttribute(gl, 1)); if (mat4) g.applyMatrix4(mat4); return g;
}
// 움직이는 모델: 부품마다 한 덩어리로
export function bakeParts(root) { const by = new Map(); root.traverse(o => { if (ok(o) && !o.children.length && o.parent && o.parent.children.filter(c => c.isMesh).length) (by.get(o.parent) || by.set(o.parent, []).get(o.parent)).push(o); }); for (const [p, list] of by) { const multi = list.filter(o => o.name.startsWith(p.name) || list.length > 1); if (multi.length > 1 && multi.every(o => o.position.lengthSq() < 1e-12 && Math.abs(o.quaternion.w) > .99999 && Math.abs(o.scale.x - 1) < 1e-6)) { const g = mergeGeometries(multi.map(o => painted(o))), m = new THREE.Mesh(g, PAINT); multi.forEach(o => p.remove(o)); p.add(m); } } root.traverse(o => { if (ok(o) && o.material !== PAINT) { o.geometry = painted(o); o.material = PAINT; } }); return root; }
// 움직이지 않는 무대: 통째로 한 덩어리로 (userData.live가 붙은 것은 뺀다)
export function bakeStatic(root, mat = PAINT) { root.updateMatrixWorld(true); const inv = root.matrixWorld.clone().invert(), gs = [], dead = []; const go = o => { if (o.userData.live) return; if (ok(o)) { gs.push(painted(o, inv.clone().multiply(o.matrixWorld))); dead.push(o); } o.children.forEach(go); }; root.children.forEach(go); if (!gs.length) return root; dead.forEach(o => { if (o.children.length) o.geometry = new THREE.BufferGeometry(), o.visible = true, o.material = PAINT; else o.removeFromParent(); }); root.add(new THREE.Mesh(mergeGeometries(gs), mat)); return root; }
