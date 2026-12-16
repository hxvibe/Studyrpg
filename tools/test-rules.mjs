// node tools/test-rules.mjs : 스테이지 10개의 정답과 오답 판정을 확인한다.
import assert from 'node:assert/strict';
import { STAGES, judge, fromVertex, answerCurve, height, landing, frac, stars, hintLevel } from '../js/rules.js';
const all = []; for (let p = .5; p <= 2.5; p += .5) for (let q = .5; q <= 4; q += .5) all.push([p, q]);
const expect = { 0: 8, 1: 8, 2: 2, 3: 3, 4: 1, 5: 1, 6: 3, 9: 1 };   // 끌어서 맞힐 수 있는 꼭짓점의 수
STAGES.forEach((s, i) => {
  assert.equal(judge(s, answerCurve(s)).type, 'hit', `${i + 1}번 정답`);
  if (s.mode === 'drag') { const ok = all.filter(([p, q]) => judge(s, fromVertex(p, q)).type === 'hit'); assert.equal(ok.length, expect[i], `${i + 1}번 정답 수 ${JSON.stringify(ok)}`); }
});
const pick = k => ({ p: k / 2, q: k * k / 4, a: -1 });
assert.equal(judge(STAGES[7], pick(2)).type, 'short'); assert.equal(judge(STAGES[7], pick(3)).type, 'short');
assert.equal(judge(STAGES[8], { p: 2, q: 1, a: -1 }).type, 'origin'); assert.equal(judge(STAGES[8], { p: 2, q: 4, a: -1 }).type, 'long');
assert.equal(judge(STAGES[2], fromVertex(2, 3)).type, 'wall'); assert.equal(judge(STAGES[9], fromVertex(2, 3.5)).type, 'ceiling'); assert.equal(judge(STAGES[9], fromVertex(2, 2.5)).type, 'wall');
assert.equal(judge(STAGES[5], fromVertex(2, 3)).type, 'ring');
assert.ok(Math.abs(height(fromVertex(2, 3), 1) - 2.25) < 1e-9); assert.ok(Math.abs(landing(fromVertex(1.5, 2)) - 3) < 1e-9);
assert.deepEqual(frac(-.75), [-3, 4]); assert.deepEqual(frac(-8 / 9), [-8, 9]); assert.deepEqual(frac(4), [4, 1]);
assert.deepEqual([1, 2, 3, 4, 10].map(stars), [3, 2, 2, 1, 1]); assert.deepEqual([0, 3, 6, 9].map(hintLevel), [0, 1, 2, 3]);
console.log('규칙 시험 통과: 스테이지', STAGES.length, '개');
