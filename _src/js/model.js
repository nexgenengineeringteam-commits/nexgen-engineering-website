/* NexGen hero model. An original, illustrative building: portal-frame hall, two-storey
   office wing and the stormwater system that serves them. Geometry in metres, y up. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, LineSegments, BufferGeometry,
  Float32BufferAttribute, BoxGeometry, CylinderGeometry, ExtrudeGeometry, Shape, EdgesGeometry,
  MeshLambertMaterial, LineBasicMaterial, LineDashedMaterial, HemisphereLight, DirectionalLight,
  Color, Vector3, Matrix4, Quaternion, SRGBColorSpace, DoubleSide
} from 'three';

const V = (x, y, z) => new Vector3(x, y, z);

/* merge non-indexed geometries: position + normal only */
function merge(list) {
  const p = [], n = [];
  for (const g0 of list) { const g = g0.index ? g0.toNonIndexed() : g0; p.push(...g.attributes.position.array); n.push(...g.attributes.normal.array); }
  const g = new BufferGeometry();
  g.setAttribute('position', new Float32BufferAttribute(p, 3)); g.setAttribute('normal', new Float32BufferAttribute(n, 3));
  return g;
}
function mergeEdges(list, angle = 28) {
  const p = []; for (const g of list) p.push(...new EdgesGeometry(g, angle).attributes.position.array);
  const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(p, 3)); return g;
}

/* steel I-section between two points; web stays vertical */
function iBeam(a, b, h = .36, w = .2, tf = .035, tw = .025, roll = 0) {
  const s = new Shape(), H = h / 2, W = w / 2, T = tw / 2;
  [[-W, -H], [W, -H], [W, -H + tf], [T, -H + tf], [T, H - tf], [W, H - tf], [W, H], [-W, H], [-W, H - tf], [-T, H - tf], [-T, -H + tf], [-W, -H + tf]]
    .forEach((q, i) => i ? s.lineTo(...q) : s.moveTo(...q)); s.closePath();
  const d = b.clone().sub(a), L = d.length(); d.normalize();
  const g = new ExtrudeGeometry(s, { depth: L, bevelEnabled: false });
  let up = Math.abs(d.y) > .98 ? V(1, 0, 0) : V(0, 1, 0);
  if (roll) up = up.applyAxisAngle(d, roll);
  const x = up.clone().cross(d).normalize(), y = d.clone().cross(x).normalize();
  g.applyMatrix4(new Matrix4().makeBasis(x, y, d).setPosition(a)); return g;
}
function bar(a, b, t = .1, u = t) {
  const d = b.clone().sub(a), L = d.length(), g = new BoxGeometry(t, u, L); g.translate(0, 0, L / 2);
  const q = new Quaternion().setFromUnitVectors(V(0, 0, 1), d.normalize());
  g.applyQuaternion(q); g.translate(a.x, a.y, a.z); return g;
}
function pipe(a, b, r = .16) {
  const d = b.clone().sub(a), L = d.length(), g = new CylinderGeometry(r, r, L, 14); g.translate(0, L / 2, 0);
  g.applyQuaternion(new Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize())); g.translate(a.x, a.y, a.z); return g;
}
const box = (x0, x1, y0, y1, z0, z1) => { const g = new BoxGeometry(x1 - x0, y1 - y0, z1 - z0); g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); return g; };

function build() {
  const P = {}; const add = (k, ...g) => (P[k] = P[k] || []).push(...g);
  const F = [0, 6, 12, 18, 24], HW = 8, EAVE = 6, RIDGE = 8.1;
  /* hall: pads, slab, portal frames */
  for (const x of F) for (const s of [-1, 1]) add('footings', box(x - .85, x + .85, -1.25, -.6, s * HW - .85, s * HW + .85), box(x - .3, x + .3, -.6, -.22, s * HW - .3, s * HW + .3));
  add('slab', box(-.5, 24.3, -.22, 0, -HW - .5, HW + .5), box(-.5, 24.3, -.62, -.22, HW + .1, HW + .5), box(-.5, 24.3, -.62, -.22, -HW - .5, -HW - .1), box(-.5, -.1, -.62, -.22, -HW - .1, HW + .1));
  for (const x of F) {
    for (const s of [-1, 1]) {
      add('columns', iBeam(V(x, 0, s * HW), V(x, EAVE, s * HW), .42, .24, .04, .03, Math.PI / 2));
      add('rafters', iBeam(V(x, EAVE, s * HW), V(x, RIDGE, 0), .4, .2), bar(V(x, EAVE - .75, s * (HW - .2)), V(x, EAVE + .28, s * (HW - 2.2)), .1, .05));
    }
  }
  const roofY = z => RIDGE - (RIDGE - EAVE) * Math.abs(z) / HW;
  for (const s of [-1, 1]) {
    for (let i = 0; i <= 5; i++) { const z = s * (.35 + i * 1.5); add('purlins', bar(V(-.3, roofY(z) + .3, z), V(24, roofY(z) + .3, z), .07, .16)); }
    for (const y of [1.6, 3.2, 4.8]) add('purlins', bar(V(-.1, y, s * (HW + .28)), V(24, y, s * (HW + .28)), .07, .14));
  }
  /* bracing in the end bay: walls and roof plane */
  for (const s of [-1, 1]) {
    add('bracing', bar(V(0, .2, s * HW), V(6, EAVE - .2, s * HW), .06), bar(V(6, .2, s * HW), V(0, EAVE - .2, s * HW), .06));
    for (const [z0, z1] of [[8, 4], [4, 0]]) add('bracing', bar(V(0, roofY(z0), s * z0), V(6, roofY(z1), s * z1), .05), bar(V(6, roofY(z0), s * z0), V(0, roofY(z1), s * z1), .05));
  }
  /* office wing: two suspended levels and a concrete core */
  const X = [24, 29.2, 34.4], Z = [-8, -2.7, 2.7, 8], L1 = 3.5, L2 = 7;
  for (const x of X) for (const z of Z) {
    if (x === 24 && Math.abs(z) === 8) continue;
    add('footings', box(x - .7, x + .7, -1.25, -.6, z - .7, z + .7), box(x - .28, x + .28, -.6, -.22, z - .28, z + .28));
    add('wingcols', iBeam(V(x, 0, z), V(x, L2, z), .26, .24, .03, .025));
  }
  add('slab', box(24.3, 34.9, -.22, 0, -8.5, 8.5), box(34.5, 34.9, -.62, -.22, -8.5, 8.5), box(24.3, 34.5, -.62, -.22, 8.1, 8.5));
  for (const y of [L1, L2]) {
    for (const x of X) add('floors', iBeam(V(x, y - .2, -8), V(x, y - .2, 8), .36, .18));
    for (let z = -8; z <= 8.01; z += 1.6) add('joists', bar(V(24, y - .14, z), V(34.4, y - .14, z), .07, .22));
  }
  add('deck', box(24, 34.75, L1, L1 + .14, -8.35, 8.35));
  add('core', box(25, 25.2, 0, 8.5, -7.6, -4.2), box(28, 28.2, 0, 8.5, -7.6, -4.2), box(25.2, 28, 0, 8.5, -7.6, -7.4), box(25.2, 28, 2.5, 8.5, -4.4, -4.2));
  /* stormwater: gutters, downpipes, in-ground line at fall, pits, detention, outlet */
  const inv = x => -.85 - (x / 46) * 1.0;
  for (const s of [-1, 1]) add('gutters', box(-.4, 24.2, EAVE + .05, EAVE + .27, s * (HW + .42) - .14, s * (HW + .42) + .14));
  for (const x of [1.6, 12, 22.4]) { add('gutters', pipe(V(x, EAVE + .05, HW + .46), V(x, -.6, HW + .46), .09)); add('pipes', pipe(V(x, -.6, HW + .46), V(x, inv(x) + .1, 11.4), .11)); }
  for (const x of [1.6, 22.4]) add('gutters', pipe(V(x, EAVE + .05, -HW - .46), V(x, -.5, -HW - .46), .09));
  add('pipes', pipe(V(-3.4, inv(0) + .12, -HW - .46), V(-3.4, inv(0), 11.4), .15), pipe(V(1.6, -.5, -HW - .46), V(-3.4, inv(0) + .12, -HW - .46), .11), pipe(V(22.4, -.5, -HW - .46), V(1.6, -.6, -HW - .46), .11));
  const run = [-3.4, 12, 27, 36.4];
  for (let i = 0; i < 3; i++) add('pipes', pipe(V(run[i], inv(run[i]), 11.4), V(run[i + 1], inv(run[i + 1]), 11.4), .2));
  for (const x of run.slice(0, 3)) add('pits', box(x - .5, x + .5, inv(x) - .45, .02, 10.9, 11.9));
  for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) add('tank', box(36.4 + i * 1.7, 38 + i * 1.7, -3, -1.45, 5.6 + j * 1.7, 7.2 + j * 1.7));
  add('pipes', pipe(V(41.4, -2.5, 11.4), V(46, -2.75, 11.4), .2)); add('pits', box(45.5, 46.5, -3.15, .02, 10.9, 11.9));
  /* architect's envelope */
  const quad = (a, b, c, d) => { const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute([...a, ...b, ...c, ...a, ...c, ...d], 3)); g.computeVertexNormals(); return g; };
  for (const s of [-1, 1]) {
    add('skin', quad([-.4, EAVE + .4, s * 8.5], [24.1, EAVE + .4, s * 8.5], [24.1, RIDGE + .45, 0], [-.4, RIDGE + .45, 0]), quad([-.2, 0, s * 8.45], [24, 0, s * 8.45], [24, EAVE + .3, s * 8.45], [-.2, EAVE + .3, s * 8.45]));
  }
  add('skin', quad([-.3, 0, -8.45], [-.3, 0, 8.45], [-.3, EAVE + .3, 8.45], [-.3, EAVE + .3, -8.45]));
  add('glass', box(24.15, 34.95, 0, 7.5, -8.6, 8.6));
  return P;
}

const DEF = { /* colour, focus group */
  footings: [0x7d92ab, 's'], slab: [0x8297b0, 's'], columns: [0xe3c07e, 's'], rafters: [0xe3c07e, 's'], purlins: [0x8fb0d3, 's'], bracing: [0xf0d9a4, 's'],
  wingcols: [0xe3c07e, 's'], floors: [0xe3c07e, 's'], joists: [0x8fb0d3, 's'], deck: [0x93a7bf, 's'], core: [0x9fb1c6, 's'],
  gutters: [0x5db4ea, 'd'], pipes: [0x4ba3d9, 'd'], pits: [0x7cc4f0, 'd'], tank: [0x3b8fc6, 'd'], skin: [0xdfe9f5, 'a'], glass: [0xbcd9f2, 'a']
};
/* opacity of each group in each view */
const VIEW = { all: { s: 1, d: 1, a: .07 }, structure: { s: 1, d: .1, a: 0 }, drainage: { s: .13, d: 1, a: 0 }, architecture: { s: .22, d: .12, a: .34 }, line: { s: 0, d: 0, a: 0 }, frame: { s: 1, d: 0, a: 0 } };
const ORDER = ['footings', 'slab', 'pits', 'pipes', 'tank', 'columns', 'wingcols', 'rafters', 'core', 'floors', 'bracing', 'joists', 'purlins', 'deck', 'gutters', 'skin', 'glass'];

export function mount(host, opt = {}) {
  const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power', preserveDrawingBuffer: !!opt.still });
  renderer.setPixelRatio(opt.dpr || Math.min(devicePixelRatio, 2)); renderer.outputColorSpace = SRGBColorSpace; renderer.setClearColor(0, 0);
  const cv = renderer.domElement; cv.setAttribute('aria-hidden', 'true'); host.appendChild(cv);
  const scene = new Scene(), root = new Group(); scene.add(root); root.position.set(-22, 0, -2);
  const pivot = new Group(); scene.add(pivot); pivot.add(root);
  scene.add(new HemisphereLight(0xe8f1fb, 0x24405e, 2.1)); const k = new DirectionalLight(0xffffff, 2.3); k.position.set(18, 30, 26); scene.add(k);
  const f = new DirectionalLight(0x9cc4ea, .7); f.position.set(-30, 10, 12); scene.add(f);
  const cam = new PerspectiveCamera(20, 1, 10, 400);
  const P = build(), parts = {};
  const ghost = [];
  for (const key of ORDER) {
    const [c, grp] = DEF[key], m = new MeshLambertMaterial({ color: c, transparent: true, opacity: 1, side: grp === 'a' ? DoubleSide : 0, depthWrite: grp !== 'a', polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 });
    const g = new Group(), mesh = new Mesh(merge(P[key]), m);
    const eg = mergeEdges(P[key], key === 'pipes' || key === 'gutters' ? 40 : 28);
    const lm = new LineBasicMaterial({ color: new Color(c).multiplyScalar(grp === 'a' ? 1 : .42), transparent: true, opacity: 1 });
    g.add(mesh, new LineSegments(eg, lm)); if (grp === 'a') mesh.renderOrder = 5; root.add(g); parts[key] = { g, m, lm, grp };
    if (grp !== 'a') ghost.push(eg);
  }
  const gm = new LineBasicMaterial({ color: 0x8fb6dc, transparent: true, opacity: 0 }); const gg = new Group(); ghost.forEach(e => gg.add(new LineSegments(e, gm))); root.add(gg);
  /* site boundary and ground line */
  const bg = new BufferGeometry(); const B = [-6.5, 49, -12, 14.5]; bg.setAttribute('position', new Float32BufferAttribute([B[0], 0, B[2], B[1], 0, B[2], B[1], 0, B[2], B[1], 0, B[3], B[1], 0, B[3], B[0], 0, B[3], B[0], 0, B[3], B[0], 0, B[2]], 3));
  const bl = new LineSegments(bg, new LineDashedMaterial({ color: 0x6f8fb3, dashSize: 1.5, gapSize: .7, transparent: true, opacity: .8 })); bl.computeLineDistances(); root.add(bl);

  let az = opt.az ?? -.62, el = opt.el ?? .36, view = opt.view || 'all', cur = { ...VIEW[view] }, from = cur, to = cur, t0 = 0, raf = 0, build0 = -1, ghostO = opt.ghost ?? 0, vel = 0, drag = null, aim = az, alive = true, bp = -1, off = 0;
  function frame() {
    const w = host.clientWidth, h = host.clientHeight; if (!w || !h) return; renderer.setSize(w, h, false);
    cam.aspect = w / h; const fit = 62 / Math.min(cam.aspect, 1.62), D = (fit / 2) / Math.tan(cam.fov * Math.PI / 360) * (1 / 1.0);
    const d = (62 / cam.aspect / 2) / Math.tan(cam.fov * Math.PI / 360), dh = (27 / 2) / Math.tan(cam.fov * Math.PI / 360), r = Math.max(d, dh) * (opt.zoom || 1);
    cam.position.set(Math.sin(-az) * Math.cos(el) * r, Math.sin(el) * r + 2, Math.cos(az) * Math.cos(el) * r); cam.lookAt(opt.lx || 0, opt.ly ?? 2, 0); cam.updateProjectionMatrix();
  }
  const ease = t => 1 - Math.pow(1 - t, 4);
  /* scroll build: structure, then drainage, then the architect's envelope, then everything together */
  const SEQ = ['footings', 'slab', 'columns', 'wingcols', 'rafters', 'core', 'floors', 'joists', 'bracing', 'purlins', 'deck', 'pits', 'pipes', 'tank', 'gutters', 'skin', 'glass'];
  const START = Object.fromEntries(SEQ.map((k, i) => [k, i < 11 ? .03 + i * .026 : i < 15 ? .335 + (i - 11) * .05 : .64 + (i - 15) * .04]));
  const KEYS = [[0, 1, 0, 0], [.33, 1, 0, 0], [.4, .42, 1, 0], [.58, .42, 1, 0], [.68, .6, .45, .32], [.8, .6, .45, .32], [.9, 1, 1, .07], [1, 1, 1, .07]];
  const mixAt = p => { let i = 1; while (i < KEYS.length - 1 && p > KEYS[i][0]) i++; const a = KEYS[i - 1], b = KEYS[i], t = Math.min(1, Math.max(0, (p - a[0]) / (b[0] - a[0]))); return { s: a[1] + (b[1] - a[1]) * t, d: a[2] + (b[2] - a[2]) * t, a: a[3] + (b[3] - a[3]) * t }; };
  function paint(now) {
    for (const key of ORDER) {
      const q = parts[key]; let o = cur[q.grp], rise = 0; if (key === 'gutters' && o < .14) o = 0;
      if (build0 >= 0) { const i = ORDER.indexOf(key), t = Math.min(1, Math.max(0, (now - build0 - i * 120) / 700)); o *= Math.min(1, t * 1.6); rise = (1 - ease(t)) * (key === 'footings' || q.grp === 'd' && key !== 'gutters' ? -2.2 : 2.6); }
      if (bp >= 0) { const t = Math.min(1, Math.max(0, (bp - START[key]) / .07)); o *= Math.min(1, t * 1.5); rise = (1 - ease(t)) * (key === 'footings' || q.grp === 'd' && key !== 'gutters' ? -3 : 4.5); }
      q.g.position.y = rise; q.m.opacity = o; q.lm.opacity = Math.min(1, o * (q.grp === 'a' ? 2.2 : 1)); q.g.visible = o > .004; q.m.depthWrite = q.grp !== 'a' && o > .5;
    }
    gm.opacity = build0 >= 0 ? .5 * (1 - Math.min(1, Math.max(0, (now - build0 - 1500) / 1000))) : bp >= 0 ? .34 * (1 - Math.min(1, bp / .34)) : ghostO; gg.visible = gm.opacity > .004;
    frame(); renderer.render(scene, cam);
  }
  function tick(now) {
    raf = 0; let more = false;
    if (t0) { const t = Math.min(1, (now - t0) / 380), e = ease(t); cur = { s: from.s + (to.s - from.s) * e, d: from.d + (to.d - from.d) * e, a: from.a + (to.a - from.a) * e }; if (t < 1) more = true; else t0 = 0; }
    if (build0 >= 0) { if (now - build0 > ORDER.length * 120 + 900) build0 = -1; more = true; }
    if (!drag && bp < 0 && Math.abs(vel) > .0002) { az += vel; aim = az; vel *= .93; more = true; }
    if (Math.abs(aim - az) > .0006) { az += (aim - az) * (drag ? .35 : bp >= 0 ? .14 : .06); more = true; }
    paint(now); if (more && alive) ask();
  }
  function ask() { if (!raf && alive) raf = requestAnimationFrame(tick); }
  new ResizeObserver(ask).observe(host);
  const base = az;
  if (!opt.still) {
    host.addEventListener('pointerdown', e => { if (e.button) return; drag = { x: e.clientX, a: az }; vel = 0; host.setPointerCapture(e.pointerId); host.classList.add('is-drag'); });
    host.addEventListener('pointermove', e => { if (!drag) return; const a = drag.a + (e.clientX - drag.x) * .0052; vel = (a - aim) * .35; aim = a; ask(); });
    const end = () => { if (!drag) return; off += aim - drag.a; drag = null; host.classList.remove('is-drag'); ask(); };
    host.addEventListener('pointerup', end); host.addEventListener('pointercancel', end);
  }
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); alive = false; host.dispatchEvent(new CustomEvent('model-lost')); });
  const api = {
    setView(v) { if (!VIEW[v]) return; from = { ...cur }; to = VIEW[v]; t0 = performance.now(); ask(); },
    scrub(p) { bp = Math.min(1, Math.max(0, p)); cur = mixAt(bp); if (!drag) { aim = -1.2 + bp * .78 + off; } ask(); },
    nudge(d) { aim = az + d; vel = 0; ask(); },
    assemble() { build0 = performance.now(); ask(); },
    now() { paint(performance.now()); return cv; }, reset() { aim = base; ask(); }
  };
  paint(performance.now()); return api;
}
