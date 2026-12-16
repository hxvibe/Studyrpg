// 게임 규칙: 포물선 계산과 명중 판정. 화면과 무관해서 node로 시험할 수 있다.
export const STEP = 0.5;
export const EPS = 1e-6;

// 원점에서 출발하는 포물선. 꼭짓점 (p, q)
export const fromVertex = (p, q) => ({ p, q, a: -q / (p * p) });
export const height = (c, x) => c.a * (x - c.p) ** 2 + c.q;
export const landing = c => c.a < 0 && c.q > 0 ? c.p + Math.sqrt(-c.q / c.a) : 0;
export const snap = v => Math.round(v / STEP) * STEP;

const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
export function frac(v, maxDen = 200) {            // 소수를 기약분수로
  for (let d = 1; d <= maxDen; d++) { const n = Math.round(v * d); if (Math.abs(n / d - v) < 1e-9) { const g = gcd(n, d) || 1; return [n / g, d / g]; } }
  return [v, 1];
}

/* 한 발의 결과
   type: hit | wall | ceiling | ring | short | long | origin   x: 멈춘 곳, note: 이유에 쓸 값 */
export function judge(s, c) {
  if (Math.abs(height(c, 0)) > 1e-6) return { type: 'origin', x: 0, h: height(c, 0) };
  const L = landing(c), ev = [];
  for (const w of s.walls || []) if (w.x < L - EPS && height(c, w.x) <= w.h + EPS) ev.push({ type: 'wall', x: w.x, h: height(c, w.x), wall: w });
  if (s.ceiling !== undefined && c.q >= s.ceiling - EPS) { const d = Math.sqrt((c.q - s.ceiling) / -c.a) || 0; ev.push({ type: 'ceiling', x: c.p - d, h: s.ceiling }); }
  ev.sort((a, b) => a.x - b.x);
  if (ev.length) return ev[0];
  if (Math.abs(L - s.target) > .02) return { type: L < s.target ? 'short' : 'long', x: L };
  if (s.ring && Math.abs(height(c, s.ring.x) - s.ring.y) > .02) return { type: 'ring', x: L, h: height(c, s.ring.x) };
  return { type: 'hit', x: L };
}
export const stars = shots => shots <= 1 ? 3 : shots <= 3 ? 2 : 1;
export const hintLevel = misses => misses >= 9 ? 3 : misses >= 6 ? 2 : misses >= 3 ? 1 : 0;

// mode: drag(꼭짓점 끌기) | pick(식 고르기) | fill(빈칸 채우기).  preview: 궤적을 미리 보여 줄지
export const STAGES = [
  { name: '첫 발', target: 4, mode: 'drag', preview: true, answer: [2, 1], creature: 'A07_sand_fox',
    learn: '꼭짓점을 끌면 포물선이 바뀐다', say: '빛나는 별을 잡고 끌어 봐. 포물선이 따라 움직여!' },
  { name: '한가운데', target: 3, mode: 'drag', preview: true, answer: [1.5, 2], creature: 'B09_cactus_hedgehog',
    learn: '축은 출발점과 도착점의 한가운데', say: '표적이 3에 있어. 그럼 별은 어디쯤 있어야 할까?' },
  { name: '벽 너머', target: 4, walls: [{ x: 2, h: 3 }], mode: 'drag', preview: true, answer: [2, 4], creature: 'B10_spring_lizard',
    learn: '꼭짓점의 y좌표가 가장 높은 곳이다', say: '벽이 3이나 돼. 제일 높은 곳이 벽 위로 가야 해.' },
  { name: '코앞의 벽', target: 4, walls: [{ x: 1, h: 2 }], mode: 'drag', preview: true, answer: [2, 3], creature: 'D01_leaf_deer',
    learn: '꼭짓점이 아닌 곳의 높이도 식으로 구한다', say: '벽이 대포 바로 앞이야. x에 1을 넣으면 높이가 얼마지?' },
  { name: '고리 통과', target: 4, ring: { x: 2, y: 2 }, mode: 'drag', preview: true, answer: [2, 2], creature: 'D02_echo_frog',
    learn: '최댓값이 2인 이차함수', say: '고리 한가운데를 지나가게 해 봐. 제일 높은 값이 딱 2야.' },
  { name: '비스듬한 고리', target: 4, ring: { x: 1, y: 3 }, mode: 'drag', preview: true, answer: [2, 4], creature: 'E01_volt_squirrel',
    learn: '지나는 점으로 식 구하기', say: '고리가 (1, 3)에 있어. x=1일 때 y=3이 되는 포물선이야.' },
  { name: '쌍둥이 벽', target: 4, walls: [{ x: 1, h: 1.5 }, { x: 3, h: 2 }], mode: 'drag', preview: true, answer: [2, 3], creature: 'E02_cloud_sheep',
    learn: '축에서 같은 거리면 높이도 같다', say: 'x=1과 x=3은 축에서 똑같이 떨어져 있어. 그럼 높이는?' },
  { name: '식 고르기', target: 4, mode: 'pick', preview: false, options: [2, 3, 4], answer: 4, creature: 'F01_clay_pony',
    learn: 'y=0의 해가 떨어지는 곳이다', say: '이제 궤적은 안 보여 줄게. y가 0이 되는 x를 찾아봐.' },
  { name: '빈칸 채우기', target: 2, mode: 'fill', preview: false, answer: [1, 1], creature: 'G01_book_moth',
    learn: '꼭짓점과 식 연결하기', say: '빈칸 두 개를 채워. 대포가 (0, 0)이라는 것도 잊지 마!' },
  { name: '낮은 천장', target: 4, walls: [{ x: 1, h: 2 }], ceiling: 3.5, mode: 'drag', preview: false, answer: [2, 3], creature: 'G02_ink_cat',
    learn: '조건 두 개를 한 번에 만족시키기', say: '벽은 넘고 가시에는 안 닿아야 해. 딱 하나 있어!' },
];
export function answerCurve(s) {
  if (s.mode === 'pick') return { p: s.answer / 2, q: s.answer * s.answer / 4, a: -1 };
  return fromVertex(...s.answer);
}
// 틱의 한마디. 정답은 말하지 않고 볼 곳을 짚는다.
export function missLine(s, r) {
  const n = v => String(Math.round(v * 100) / 100);
  switch (r.type) {
    case 'short': return `${n(r.x)}에 떨어졌어. 표적보다 앞이야.`;
    case 'long': return `${n(r.x)}까지 날아갔어. 표적을 지나쳤어.`;
    case 'wall': return `x=${n(r.x)}에서 높이가 ${n(r.h)}였어. 벽은 ${n(r.wall.h)}이야.`;
    case 'ceiling': return `가시에 닿았어! 최댓값이 ${n(s.ceiling)}보다 작아야 해.`;
    case 'ring': return `표적엔 갔는데 고리 자리 높이가 ${n(r.h)}였어. 고리는 ${n(s.ring.y)}이야.`;
    case 'origin': return `x에 0을 넣으면 ${n(r.h)}이 나와. 대포는 (0, 0)에 있는데?`;
  }
  return '';
}
export function hintLine(s, level) {
  const c = answerCurve(s);
  if (level === 1) return `축은 출발점과 도착점의 한가운데야. 점선을 그어 줄게.`;
  if (level === 2) return s.ring && s.ring.x !== c.p ? `고리 자리 높이를 만족하려면 꼭짓점 높이는 ${c.q}이야.` : s.walls || s.ceiling || s.ring ? `꼭짓점 높이를 ${c.q}에 맞춰 봐.` : `높이는 자유야. 축만 맞추면 돼!`;
  return '정답 궤적을 흐리게 보여 줄게. 따라 해 봐.';
}
