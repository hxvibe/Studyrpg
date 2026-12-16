// 메타 퀘스트 기본 손 모델(WebXR generic-hand). 손 추적이면 관절을 그대로 따르고, 컨트롤러면 쥔 모양으로 보여 준다.
import * as THREE from 'three';
import { GLTFLoader } from '../vendor/GLTFLoader.js';
export const SKIN = 0xf7d3b5;      // 밝은 살구색
const FINGERS = ['thumb', 'index-finger', 'middle-finger', 'ring-finger', 'pinky-finger'], SEG = { thumb: ['metacarpal', 'phalanx-proximal', 'phalanx-distal', 'tip'], f: ['metacarpal', 'phalanx-proximal', 'phalanx-intermediate', 'phalanx-distal', 'tip'] };
const names = f => (SEG[f] || SEG.f).map(s => `${f}-${s}`);
export class Hand {
  constructor() { this.root = new THREE.Group(); this.root.visible = false; this.side = null; this.k = { trigger: 0, squeeze: 0 }; }
  async load(side) {
    if (this.side === side) return; this.side = side; const g = (await new GLTFLoader().loadAsync(`hands/${side}.glb`)).scene; if (this.side !== side) return; this.root.clear(); this.root.add(g); this.model = g; this.bones = {}; this.bind = {};
    g.traverse(o => { if (o.isSkinnedMesh) { o.frustumCulled = false; o.material = new THREE.MeshStandardMaterial({ color: SKIN, roughness: .62, metalness: 0 }); } }); g.updateMatrixWorld(true); const inv = g.matrixWorld.clone().invert();
    for (const n of ['wrist', ...FINGERS.flatMap(names)]) { const b = g.getObjectByName(n); if (b) { this.bones[n] = b; this.bind[n] = inv.clone().multiply(b.matrixWorld); } } this.parentInv = this.bones.wrist.parent.matrixWorld.clone().invert().multiply(g.matrixWorld);
  }
  // 손 추적: XR 관절 자세를 그대로 복사한다
  track(hand) { if (!this.bones) return false; const w = hand.joints?.wrist; if (!w?.visible) { this.root.visible = false; return false; } for (const n in this.bones) { const j = hand.joints[n]; if (j) { this.bones[n].position.copy(j.position); this.bones[n].quaternion.copy(j.quaternion); } } this.root.visible = true; return true; }
  // 컨트롤러: 손잡이를 쥔 자세를 만들고, 방아쇠와 옆 버튼에 따라 손가락을 굽힌다
  hold(trigger, squeeze, dt) {
    if (!this.bones) return; const k = this.k, f = Math.min(1, dt * 18); k.trigger += (trigger - k.trigger) * f; k.squeeze += (squeeze - k.squeeze) * f; const s = this.side === 'right' ? 1 : -1, W = new THREE.Matrix4().makeBasis(new THREE.Vector3(0, 0, s), new THREE.Vector3(s, 0, 0), new THREE.Vector3(0, 1, 0)).setPosition(s * .034, .080, .006);
    const base = W.clone().multiply(this.bind.wrist.clone().invert()), set = (n, m) => { m = this.parentInv.clone().multiply(m); m.decompose(this.bones[n].position, this.bones[n].quaternion, this.bones[n].scale); this.bones[n].scale.set(1, 1, 1); }; set('wrist', W);
    const curl = { thumb: [.02, .30, .62 + .12 * k.squeeze, 0], 'index-finger': [0, .74 + .20 * k.trigger, .86 + .42 * k.trigger, .42 + .22 * k.trigger, 0], 'middle-finger': [0, 1.20 + .10 * k.squeeze, 1.36 + .12 * k.squeeze, .78, 0], 'ring-finger': [0, 1.24 + .10 * k.squeeze, 1.40 + .12 * k.squeeze, .80, 0], 'pinky-finger': [0, 1.26 + .10 * k.squeeze, 1.34 + .12 * k.squeeze, .76, 0] };
    for (const fg of FINGERS) { const ns = names(fg); let prev = null, pb = null; ns.forEach((n, i) => { const b = this.bind[n], m = prev ? prev.clone().multiply(pb.clone().invert().multiply(b)) : base.clone().multiply(b); m.multiply(new THREE.Matrix4().makeRotationX(-(curl[fg][i] || 0))); set(n, m); prev = m; pb = b; }); } this.root.visible = true;
  }
}
