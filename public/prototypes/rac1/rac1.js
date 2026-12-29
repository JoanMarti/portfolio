// Small runtime for the RAC1 concept prototype.
// It renders the design files' templates: {{ value }} bindings, <sc-if>, <sc-for>,
// and on* handlers, with a component that keeps state like the design tool does.
window.RAC1 = (() => {
  class DCLogic {
    constructor(render) { this._render = render; this.state = {}; }
    setState(patch) {
      const next = typeof patch === 'function' ? patch(this.state) : patch;
      this.state = { ...this.state, ...next };
      this._render();
    }
  }

  const ONE = /^\s*\{\{\s*([\w.$]+)\s*\}\}\s*$/;
  const ANY = /\{\{\s*([\w.$]+)\s*\}\}/g;
  const BOOL = new Set(['checked', 'disabled', 'selected', 'hidden', 'open']);

  const lookup = (scope, path) => {
    const keys = path.split('.');
    const owner = scope.find((s) => s && keys[0] in s);
    if (!owner) return undefined;
    return keys.reduce((v, k) => (v == null ? undefined : v[k]), owner);
  };
  const text = (str, scope) => str.replace(ANY, (_, p) => { const v = lookup(scope, p); return v == null ? '' : String(v); });
  const truthy = (v) => !!v && v !== 'false';

  function build(from, scope, into) {
    for (const n of from.childNodes) {
      if (n.nodeType === 3) { into.appendChild(document.createTextNode(n.data.includes('{{') ? text(n.data, scope) : n.data)); continue; }
      if (n.nodeType !== 1) continue;
      const tag = n.localName;
      if (tag === 'sc-if') {
        const m = (n.getAttribute('value') || '').match(ONE);
        if (truthy(m ? lookup(scope, m[1]) : false)) build(n, scope, into);
        continue;
      }
      if (tag === 'sc-for') {
        const m = (n.getAttribute('list') || '').match(ONE);
        const list = (m && lookup(scope, m[1])) || [];
        const as = n.getAttribute('as');
        list.forEach((item, i) => build(n, [{ [as]: item, $index: i }, ...scope], into));
        continue;
      }
      const el = n.cloneNode(false);
      for (const a of [...el.attributes]) {
        if (a.name.startsWith('hint-')) { el.removeAttribute(a.name); continue; }
        if (!a.value.includes('{{')) continue;
        const m = a.value.match(ONE);
        if (a.name.startsWith('on') && m) {
          el.removeAttribute(a.name);
          const fn = lookup(scope, m[1]);
          let type = a.name.slice(2);
          if (type === 'change' && (el.localName === 'input' || el.localName === 'textarea') && !['checkbox', 'radio'].includes(el.type)) type = 'input';
          if (typeof fn === 'function') el.addEventListener(type, (e) => fn(e));
          continue;
        }
        const v = m ? lookup(scope, m[1]) : text(a.value, scope);
        if (BOOL.has(a.name) && !truthy(v)) { el.removeAttribute(a.name); continue; }
        el.setAttribute(a.name, v == null ? '' : String(v));
        if (a.name === 'value' && 'value' in el) el.value = v == null ? '' : String(v);
      }
      build(n.content || n, scope, el);
      into.appendChild(el);
    }
  }

  // Keep keyboard focus and the caret where they were when the page renders again.
  const pathOf = (root, node) => { const p = []; while (node && node !== root) { p.unshift([...node.parentNode.childNodes].indexOf(node)); node = node.parentNode; } return node === root ? p : null; };
  const nodeAt = (root, p) => p.reduce((n, i) => (n ? n.childNodes[i] : null), root);

  // The real weekday schedule, Europe/Madrid time. Weekends follow another schedule, so no marker then.
  const GRID = [
    [360, 720, 'El món a RAC1', '6 to 12 h'], [720, 780, 'La competència', '12 to 13 h'], [780, 840, 'Vostè primer', '13 to 14 h'],
    [840, 900, '14/15', '14 to 15 h'], [900, 1200, 'Versió RAC1', '15 to 20 h'], [1200, 1350, 'No ho sé', '20 to 22.30 h'],
    [1350, 1505, 'Tu diràs', '22.30 to 1.05 h'], [1505, 1800, 'Repeticions de matinada', '1.05 to 6 h'],
  ];
  function onAir() {
    const parts = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Madrid', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' })
      .formatToParts(new Date()).map((p) => [p.type, p.value]));
    const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
    let day = days.indexOf(parts.weekday), min = +parts.hour * 60 + +parts.minute;
    if (min < 360) { min += 1440; day = (day + 6) % 7; } // after midnight still belongs to the night before
    if (day > 4) return null;
    return GRID.find(([a, b]) => min >= a && min < b) || null;
  }
  function showNow() {
    const el = document.querySelector('[data-now]');
    if (!el) return;
    const now = onAir();
    el.hidden = !now;
    if (now) el.innerHTML = '<i aria-hidden="true"></i>On air right now: ' + now[2] + ', ' + now[3];
  }

  function mount(defs) {
    const app = document.getElementById('app');
    const mq = matchMedia('(max-width: 899px)');
    let comp, tpl;
    const render = () => {
      const active = document.activeElement;
      const path = app.contains(active) ? pathOf(app, active) : null;
      const sel = active && 'selectionStart' in active ? [active.selectionStart, active.selectionEnd] : null;
      const frag = document.createDocumentFragment();
      build(tpl, [comp.renderVals()], frag);
      app.replaceChildren(frag);
      if (path) {
        const n = nodeAt(app, path);
        if (n && n.focus) { n.focus({ preventScroll: true }); if (sel && 'setSelectionRange' in n) try { n.setSelectionRange(sel[0], sel[1]); } catch (e) {} }
      }
    };
    const setup = () => {
      const mode = mq.matches ? 'm' : 'd';
      document.querySelectorAll('[data-helmet]').forEach((e) => e.remove());
      const helmet = document.getElementById(mode + '-helmet').content.cloneNode(true);
      helmet.querySelectorAll('style, link').forEach((e) => e.setAttribute('data-helmet', ''));
      document.head.appendChild(helmet);
      tpl = document.getElementById(mode + '-body').content;
      const Component = defs[mode](DCLogic);
      comp = new Component(render);
      render();
    };
    mq.addEventListener('change', setup);
    setup();
    showNow();
    setInterval(showNow, 60000);
  }

  return { mount };
})();
