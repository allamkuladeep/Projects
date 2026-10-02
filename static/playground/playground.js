/* Technique Playground UI: picker, session, LeetCode-style drill workspace, console, dashboard card (design §10).
 * Classic script loaded after index.html's main script; uses its globals $, esc, api, md, toast.
 * window.PG = {renderPicker, renderDrill, leave, dashboardCard}
 */
(function () {
  'use strict';
  const LEVELS = ['skeleton', 'template', 'variation'];
  const LEVEL_NAME = {skeleton: 'Skeleton', template: 'Template', variation: 'Variation'};
  const DIFFS = ['Easy', 'Medium', 'Hard'];
  const CO_NAME = {google: 'Google', amazon: 'Amazon', meta: 'Meta', apple: 'Apple', microsoft: 'Microsoft'};
  const ST_ICON = {todo: '○', attempted: '◐', passed: '●'};
  const NOTE = 'Code runs on this machine as you, with a time limit — no sandbox.';
  const MAX_CASES = 20;

  // ------------------------------------------------------------------ localStorage helpers (errors are non-fatal)
  const LS = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (_) { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (_) { return false; } },
    del(k) { try { localStorage.removeItem(k); } catch (_) { /* ignore */ } },
  };
  const J = v => JSON.stringify(v);
  const pretty = v => (v && typeof v === 'object' && v.__truncated__) ? `${v.preview}… (truncated, ${v.bytes} bytes)` : J(v);
  const dEnc = encodeURIComponent;
  const markNav = () => document.querySelectorAll('[data-nav]').forEach(a => a.classList.toggle('active', a.dataset.nav === 'playground'));

  function getSession() {
    const s = LS.get('pg.session', null);
    return s && Array.isArray(s.queue) && s.queue.length && Number.isInteger(s.pos) ? s : null;
  }

  // ================================================================== PICKER (FR-4)
  let CAT = null;                       // last catalog response
  const OPEN = LS.get('pg.picker.open', null) || {};   // expanded tree nodes: key -> bool
  let PK = null;                        // picker selection state

  function loadPicker() {
    const d = {groups: [], difficulty: [], level: 'template', companies: [], shuffle: false};
    const p = LS.get('pg.picker', {}) || {};
    return {
      groups: Array.isArray(p.groups) ? p.groups : d.groups,
      difficulty: Array.isArray(p.difficulty) ? p.difficulty : d.difficulty,
      level: LEVELS.includes(p.level) ? p.level : d.level,
      companies: Array.isArray(p.companies) ? p.companies : d.companies,
      shuffle: !!p.shuffle,
    };
  }
  const savePicker = () => LS.set('pg.picker', PK);
  const isOpen = (key, def) => (key in OPEN ? OPEN[key] : def);

  function drillMatches(d) {
    if (PK.difficulty.length && !PK.difficulty.includes(d.difficulty)) return false;
    if (PK.companies.length && !d.companies.some(c => PK.companies.includes(c))) return false;
    if (PK.level === 'variation') return d.has_variation;
    return d.levels.includes(PK.level);
  }

  function pickerIndex() {
    const byId = {};
    CAT.drills.forEach(d => { byId[d.id] = d; });
    return byId;
  }

  async function renderPicker() {
    const my = ++TOKEN;
    markNav();
    const app = $('#app');
    app.innerHTML = '<div class="pg-loading">Loading playground…</div>';
    try { CAT = await api('/api/playground/catalog'); }
    catch (e) { if (my === TOKEN) app.innerHTML = `<div class="card">Playground unavailable: ${esc(e.message)}</div>`; return; }
    if (my !== TOKEN) return;            // navigated away while loading
    PK = loadPicker();
    const known = new Set(Object.keys(CAT.groups));
    PK.groups = PK.groups.filter(g => known.has(g));
    const sess = getSession();
    app.innerHTML = `
    <div class="pg-picker">
      <aside class="pg-filters card" aria-label="Session filters">
        <div><h2 style="margin:0 0 2px;font-size:18px">Technique Playground</h2>
          <div class="pg-note">Pick techniques, then drill them at Skeleton, Template or Variation level.</div></div>
        <fieldset><legend>Difficulty</legend>
          ${DIFFS.map(d => `<label class="pg-chip"><input type="checkbox" data-f="difficulty" value="${d}" ${PK.difficulty.includes(d) ? 'checked' : ''}><span class="tag ${d}" style="margin:0">${d}</span></label>`).join('')}
          <div class="pg-note">None checked = all</div></fieldset>
        <fieldset><legend>Level</legend>
          ${LEVELS.map(l => `<label class="pg-chip"><input type="radio" name="pg-level" data-f="level" value="${l}" ${PK.level === l ? 'checked' : ''}>${LEVEL_NAME[l]}</label>`).join('')}
          <div class="pg-note">Skeleton = template with TODO blanks · Template = signatures only · Variation = twisted requirement</div></fieldset>
        <fieldset><legend>Company</legend>
          ${CAT.companies.map(c => `<label class="pg-chip"><input type="checkbox" data-f="companies" value="${c}" ${PK.companies.includes(c) ? 'checked' : ''}>${CO_NAME[c] || esc(c)}</label>`).join('')}
          <div class="pg-note">None checked = all · a drill matches if tagged with any selected company</div></fieldset>
        <div>
          <div class="pg-count" id="pg-count" aria-live="polite"></div>
          <label class="pg-chip" style="margin:6px 0 10px"><input type="checkbox" id="pg-shuffle" ${PK.shuffle ? 'checked' : ''}> Shuffle order</label>
          <button class="btn primary pg-start" id="pg-start">Start session</button>
          <div style="display:flex;gap:6px;margin-top:8px"><button class="btn" id="pg-clear" style="flex:1">Clear selection</button></div>
        </div>
        ${sess ? `<div class="pg-session-banner"><span class="small">Session in progress: <b>${sess.pos + 1} / ${sess.queue.length}</b></span>
          <a class="btn" href="#/drill/${dEnc(sess.queue[sess.pos])}">Resume</a><button class="btn" id="pg-end">End session</button></div>` : ''}
        <div class="pg-note"><b>⚠</b> ${NOTE}</div>
      </aside>
      <section class="card" style="padding:0" aria-label="Techniques">
        <div class="pg-tree" id="pg-tree"></div>
      </section>
    </div>`;
    app.querySelectorAll('[data-f]').forEach(inp => inp.addEventListener('change', () => {
      const f = inp.dataset.f;
      if (f === 'level') PK.level = inp.value;
      else {
        const set = new Set(PK[f]);
        inp.checked ? set.add(inp.value) : set.delete(inp.value);
        PK[f] = [...set];
      }
      savePicker(); renderTree();
    }));
    $('#pg-shuffle').addEventListener('change', e => { PK.shuffle = e.target.checked; savePicker(); });
    $('#pg-start').addEventListener('click', startSession);
    $('#pg-clear').addEventListener('click', () => { PK.groups = []; savePicker(); renderTree(); });
    const end = $('#pg-end');
    if (end) end.addEventListener('click', () => { LS.del('pg.session'); renderPicker(); });
    renderTree();
  }

  function selectedQueue() {
    const byId = pickerIndex();
    const sel = new Set(PK.groups);
    const q = [];
    for (const t of CAT.tracks) for (const tp of t.topics) for (const gid of tp.groups) {
      if (!sel.has(gid)) continue;
      for (const id of CAT.groups[gid].drill_ids) if (byId[id] && drillMatches(byId[id])) q.push(id);
    }
    return q;
  }

  function renderTree() {
    const byId = pickerIndex();
    const sel = new Set(PK.groups);
    const tree = $('#pg-tree');
    const focusKey = document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.key : null;
    const groupRow = gid => {
      const g = CAT.groups[gid];
      const ds = g.drill_ids.map(i => byId[i]).filter(Boolean);
      const k = ds.filter(drillMatches).length;
      const bl = g.by_level || {};
      const brk = LEVELS.filter(l => bl[l] && bl[l].total).map(l => `${LEVEL_NAME[l]} ${bl[l].passed}/${bl[l].total}`).join(' · ');
      const pct = g.total ? Math.round(100 * g.passed / g.total) : 0;
      const key = 'g:' + gid, open = isOpen(key, false);
      return `<li>
        <div class="pg-row group">
          <button class="pg-tw" data-tw="${esc(key)}" aria-expanded="${open}" aria-label="${open ? 'Collapse' : 'Expand'} ${esc(g.name)}">${open ? '▾' : '▸'}</button>
          <input type="checkbox" id="cb-${esc(gid)}" data-key="${esc(key)}" data-group="${esc(gid)}" ${sel.has(gid) ? 'checked' : ''}>
          <label for="cb-${esc(gid)}">${esc(g.name)} <span class="sub">· ${esc(g.technique || '')}</span></label>
          <span class="small ${k ? '' : 'muted'}">${k} drill${k === 1 ? '' : 's'}</span>
          <span class="pg-mastery" title="Mastery ${g.passed}/${g.total} — ${esc(brk)}"><span class="bar"><i style="width:${pct}%"></i></span><span>${g.passed}/${g.total}</span></span>
        </div>
        ${open ? `<div class="pg-drills"><div class="lv">Mastery by level: ${esc(brk) || '—'}</div>
          ${ds.map(d => `<div class="pg-drill-link st-${d.status}"><span class="st-icon" aria-hidden="true">${ST_ICON[d.status] || '○'}</span>
            <a href="#/drill/${dEnc(d.id)}" ${drillMatches(d) ? '' : 'class="muted"'}>${esc(d.title)}</a>
            <span><span class="tag ${d.difficulty}">${d.difficulty}</span></span>
            <span class="small">${d.status}${d.levels_passed.length ? ' · ' + d.levels_passed.map(l => LEVEL_NAME[l]).join(', ') : ''}</span></div>`).join('')}</div>` : ''}
      </li>`;
    };
    tree.innerHTML = `<ul aria-label="Tracks, topics and pattern groups">${CAT.tracks.map(t => {
      const tkey = 't:' + t.id, topen = isOpen(tkey, true);
      const tg = t.topics.flatMap(tp => tp.groups);
      const tn = tg.reduce((a, gid) => a + CAT.groups[gid].drill_ids.filter(i => byId[i] && drillMatches(byId[i])).length, 0);
      const tp = tg.reduce((a, gid) => a + CAT.groups[gid].passed, 0), tt = tg.reduce((a, gid) => a + CAT.groups[gid].total, 0);
      return `<li>
        <div class="pg-row track">
          <button class="pg-tw" data-tw="${esc(tkey)}" aria-expanded="${topen}" aria-label="${topen ? 'Collapse' : 'Expand'} ${esc(t.name)}">${topen ? '▾' : '▸'}</button>
          <input type="checkbox" id="cb-${esc(tkey)}" data-key="${esc(tkey)}" data-parent="${esc(J(tg))}">
          <label for="cb-${esc(tkey)}">${esc(t.name)} <span class="sub">· ${tg.length} groups · ${tn} matching drills</span></label>
          <span class="small">${tp}/${tt} passed</span>
        </div>
        ${topen ? `<ul>${t.topics.map(tp => {
          const key = 'p:' + t.id + ':' + tp.name, open = isOpen(key, true);
          const n = tp.groups.reduce((a, gid) => a + CAT.groups[gid].drill_ids.filter(i => byId[i] && drillMatches(byId[i])).length, 0);
          return `<li>
            <div class="pg-row topic">
              <button class="pg-tw" data-tw="${esc(key)}" aria-expanded="${open}" aria-label="${open ? 'Collapse' : 'Expand'} ${esc(tp.name)}">${open ? '▾' : '▸'}</button>
              <input type="checkbox" id="cb-${esc(key)}" data-key="${esc(key)}" data-parent="${esc(J(tp.groups))}">
              <label for="cb-${esc(key)}">${esc(tp.name)} <span class="sub">· ${tp.groups.length} groups · ${n} drills</span></label>
              <span></span>
            </div>
            ${open ? `<ul>${tp.groups.map(groupRow).join('')}</ul>` : ''}</li>`;
        }).join('')}</ul>` : ''}</li>`;
    }).join('')}</ul>`;
    tree.querySelectorAll('input[data-parent]').forEach(cb => cb.addEventListener('change', () => {
      const kids = JSON.parse(cb.dataset.parent);
      const s = new Set(PK.groups);
      kids.forEach(g => (cb.checked ? s.add(g) : s.delete(g)));
      PK.groups = [...s]; savePicker(); syncChecks();
    }));
    tree.querySelectorAll('input[data-group]').forEach(cb => cb.addEventListener('change', () => {
      const s = new Set(PK.groups);
      cb.checked ? s.add(cb.dataset.group) : s.delete(cb.dataset.group);
      PK.groups = [...s]; savePicker(); syncChecks();
    }));
    tree.querySelectorAll('[data-tw]').forEach(b => b.addEventListener('click', () => {
      const k = b.dataset.tw;
      const def = k.startsWith('g:') ? false : true;
      OPEN[k] = !isOpen(k, def); LS.set('pg.picker.open', OPEN); renderTree();
      const nb = tree.querySelector(`[data-tw="${CSS.escape(k)}"]`); if (nb) nb.focus();
    }));
    if (focusKey) { const el = tree.querySelector(`[data-key="${CSS.escape(focusKey)}"]`); if (el) el.focus(); }
    syncChecks();
  }

  /** Checkbox states (parents derived from children: checked / indeterminate / unchecked), count and Start button. */
  function syncChecks() {
    const tree = $('#pg-tree'); if (!tree) return;
    const sel = new Set(PK.groups);
    tree.querySelectorAll('input[data-group]').forEach(cb => { cb.checked = sel.has(cb.dataset.group); });
    tree.querySelectorAll('input[data-parent]').forEach(cb => {
      const kids = JSON.parse(cb.dataset.parent);
      const on = kids.filter(g => sel.has(g)).length;
      cb.checked = on > 0 && on === kids.length;
      cb.indeterminate = on > 0 && on < kids.length;
    });
    const n = selectedQueue().length;
    $('#pg-count').innerHTML = `${n} <small>drill${n === 1 ? '' : 's'} match · ${PK.groups.length} group${PK.groups.length === 1 ? '' : 's'} selected</small>`;
    const st = $('#pg-start');
    st.disabled = n === 0;
    st.title = n === 0 ? 'Select at least one group with matching drills' : `Start a session with ${n} drills`;
  }

  function startSession() {
    const q = selectedQueue();
    if (!q.length) return;
    if (PK.shuffle) for (let i = q.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [q[i], q[j]] = [q[j], q[i]]; }
    LS.set('pg.session', {queue: q, pos: 0, level: PK.level, created_at: Date.now()});
    location.hash = '#/drill/' + dEnc(q[0]);
  }

  // ================================================================== DRILL WORKSPACE (FR-5, FR-6)
  let state = null;
  let TOKEN = 0;

  const contractOf = (d, level) => (level === 'variation' ? d.variation : d);
  const casesKey = (st, lv) => `pg.cases.${st.id}.${lv}`;

  function freshCases(d, level) {
    const c = contractOf(d, level);
    return c.samples.map(s => caseFromInput(c, s.input));
  }
  function caseFromInput(c, input) {
    if (c.kind === 'class') return {ops: J(input.ops), args: J(input.args)};
    const o = {};
    for (const p of c.params) o[p] = J(input[p]);
    return o;
  }
  function fieldsOf(c) { return c.kind === 'class' ? ['ops', 'args'] : c.params; }

  function pickCode(d, level) {
    const ls = LS.get(`pg.code.${d.id}.${level}`, null);
    const sv = d.work && d.work[level];
    const lsOk = ls && typeof ls.code === 'string';
    const svOk = sv && typeof sv.code === 'string';
    if (lsOk && svOk) return (ls.saved_at || 0) >= (sv.saved_at || 0) ? ls.code : sv.code;
    if (lsOk) return ls.code;
    if (svOk) return sv.code;
    return d.starters[level] || '';
  }

  async function renderDrill(id) {
    const my = ++TOKEN;
    markNav();
    const app = $('#app');
    app.classList.add('pg-wide');
    app.innerHTML = '<div class="pg-loading">Loading drill…</div>';
    let d;
    try { d = await api('/api/playground/drill/' + dEnc(id)); }
    catch (e) {
      if (my !== TOKEN) return;
      app.classList.remove('pg-wide');
      app.innerHTML = `<div class="card"><h3 style="margin-top:0">Drill not found</h3><p class="muted">${esc(e.message)}</p><a class="btn" href="#/playground">← Back to the picker</a></div>`;
      return;
    }
    if (my !== TOKEN) return;
    let session = getSession();
    if (session) {
      const i = session.queue.indexOf(d.id);
      if (i < 0) session = null;
      else if (session.pos !== i) { session.pos = i; LS.set('pg.session', session); }
    }
    // In a session: the level the user switched this drill to (session.levels), else the session's level.
    let level = session ? ((session.levels && session.levels[d.id]) || session.level) : LS.get('pg.level.' + d.id, 'template');
    if (!d.levels.includes(level)) level = d.levels.includes('template') ? 'template' : d.levels[0];
    const layout = LS.get('pg.layout', {}) || {};
    state = {
      id: d.id, d, level, session, ed: null, viewer: null, busy: false, dirty: new Set(), debounce: null, idle: null,
      leftTab: 'description', conTab: 'testcase', results: {}, selChip: {}, refCode: {}, cases: {}, caseSel: {},
      t0: Date.now(), token: my, wsKey: null, onVis: null, onResize: null,
      leftPct: clamp(+layout.left_pct || 42, 20, 75), consolePx: Math.max(90, +layout.console_px || 240),
    };
    for (const lv of d.levels) {
      const saved = LS.get(casesKey(state, lv), null);
      const flds = fieldsOf(contractOf(d, lv));
      state.cases[lv] = Array.isArray(saved) && saved.length && saved.every(c => c && flds.every(f => typeof c[f] === 'string'))
        ? saved.slice(0, MAX_CASES) : freshCases(d, lv);
      state.caseSel[lv] = 0;
    }
    LS.set('pg.level.' + d.id, level);
    app.innerHTML = workspaceHtml();
    const ws = $('.pg-ws');
    sizeWorkspace();
    applyLayout();
    bindWorkspace(ws);
    renderLeft();
    renderConsole();
    // editor
    const values = {};
    for (const lv of d.levels) values[lv] = pickCode(d, lv);
    const host = $('#pg-editor');
    host.innerHTML = '<div class="pg-loading">Loading editor…</div>';
    try { await PGEditor.load(); } catch (e) { console.warn('[playground] Monaco failed to load:', e); }
    if (my !== TOKEN || !state) return;
    host.innerHTML = '';
    state.ed = PGEditor.create(host, {
      values, level, onRun: run, onSubmit: () => submit(), onSave: saveNow,
      onChange: lv => markDirty(lv),
    });
    state.ed.focus();
  }

  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  function workspaceHtml() {
    const {d, session, level} = state;
    const p = d.progress || {};
    const st = (p.passes || 0) > 0 ? 'passed' : (p.attempts || 0) > 0 ? 'attempted' : 'todo';
    return `
    <div class="pg-ws" tabindex="-1">
      <div class="pg-bar">
        <a class="btn" href="#/playground" title="Back to the picker">☰ Picker</a>
        ${session ? `<button class="btn" id="pg-prev" ${session.pos <= 0 ? 'disabled' : ''} aria-label="Previous drill">← Prev</button>
          <span class="pos" aria-label="Drill ${session.pos + 1} of ${session.queue.length}">${session.pos + 1} / ${session.queue.length}</span>
          <button class="btn" id="pg-next" ${session.pos >= session.queue.length - 1 ? 'disabled' : ''} aria-label="Next drill">Next →</button>` : ''}
        <h2>${esc(d.title)}</h2>
        <span class="tag ${d.difficulty}">${d.difficulty}</span>
        <span class="small muted">${esc(d.group_name)} · ${esc(d.topic)}</span>
        <span class="small st-${st}" id="pg-status"><span class="st-icon" aria-hidden="true">${ST_ICON[st]}</span> ${st}</span>
        <span class="grow"></span>
        <span class="pg-note" title="${esc(NOTE)}">ⓘ Your code runs locally, unsandboxed</span>
      </div>
      <div class="pg-grid" id="pg-grid">
        <section class="pg-pane" aria-label="Problem">
          <div class="pg-tabs" role="tablist" aria-label="Problem panel" id="pg-ltabs">
            ${[['description', 'Description'], ['hints', 'Hints'], ['reference', 'Reference'], ['related', 'Related Problems']].map(([k, l]) =>
              `<button class="pg-tab" role="tab" id="lt-${k}" aria-controls="pg-left" data-lt="${k}" aria-selected="${state.leftTab === k}" tabindex="${state.leftTab === k ? 0 : -1}">${l}</button>`).join('')}
          </div>
          <div class="pg-tabbody" id="pg-left" role="tabpanel" tabindex="0"></div>
        </section>
        <div class="pg-split-v" id="pg-sv" role="separator" tabindex="0" aria-orientation="vertical" aria-label="Resize problem and editor panels" aria-valuemin="20" aria-valuemax="75"></div>
        <div class="pg-right">
          <section class="pg-pane" style="flex:1" aria-label="Code">
            <div class="pg-toolbar">
              <div class="pg-seg" role="radiogroup" aria-label="Level" id="pg-levels">
                ${d.levels.map(l => `<button role="radio" data-lv="${l}" aria-checked="${l === level}" tabindex="${l === level ? 0 : -1}">${LEVEL_NAME[l]}</button>`).join('')}
              </div>
              <button class="btn" id="pg-reset" title="Restore this level's starter">↺ Reset</button>
              <span class="grow"></span>
              <span class="small muted" id="pg-saved" aria-live="polite"></span>
              <button class="btn pg-run" id="pg-run" title="Run samples + your testcases (Ctrl+Enter)">▶ Run</button>
              <button class="btn pg-submit" id="pg-submit" title="Submit: samples + ${d.random_cases} random cases (Ctrl+')">⬆ Submit</button>
            </div>
            <div class="pg-editor" id="pg-editor"></div>
          </section>
          <div class="pg-split-h" id="pg-sh" role="separator" tabindex="0" aria-orientation="horizontal" aria-label="Resize editor and console"></div>
          <section class="pg-pane pg-console" id="pg-console" aria-label="Console">
            <div class="pg-tabs" role="tablist" aria-label="Console" id="pg-ctabs">
              ${[['testcase', 'Testcase'], ['result', 'Result']].map(([k, l]) =>
                `<button class="pg-tab" role="tab" id="ct-${k}" aria-controls="pg-con" data-ct="${k}" aria-selected="${state.conTab === k}" tabindex="${state.conTab === k ? 0 : -1}">${l}</button>`).join('')}
            </div>
            <div class="pg-tabbody" id="pg-con" role="tabpanel" tabindex="0"></div>
            <div class="pg-foot"><span>⚠ ${NOTE}</span><span>Ctrl+Enter Run · Ctrl+' Submit · Ctrl+/ comment · Ctrl+M toggles Tab-to-move-focus</span></div>
          </section>
        </div>
      </div>
    </div>`;
  }

  function sizeWorkspace() {
    const ws = $('.pg-ws'); if (!ws) return;
    const h = document.querySelector('header');
    ws.style.setProperty('--pg-h', `${window.innerHeight - (h ? h.offsetHeight : 0)}px`);
  }
  function applyLayout() {
    const grid = $('#pg-grid'), con = $('#pg-console'), sv = $('#pg-sv');
    if (!grid) return;
    grid.style.setProperty('--pg-left', state.leftPct + '%');
    sv.setAttribute('aria-valuenow', String(Math.round(state.leftPct)));
    const right = $('.pg-right');
    const maxC = right ? Math.max(90, right.clientHeight * 0.7) : 600;
    state.consolePx = clamp(state.consolePx, 90, maxC);
    con.style.setProperty('--pg-console', state.consolePx + 'px');
    $('#pg-sh').setAttribute('aria-valuenow', String(Math.round(state.consolePx)));
    if (state.ed) state.ed.layout();
  }
  const saveLayout = () => LS.set('pg.layout', {left_pct: Math.round(state.leftPct * 10) / 10, console_px: Math.round(state.consolePx)});

  function bindSplitters() {
    const sv = $('#pg-sv'), sh = $('#pg-sh'), grid = $('#pg-grid'), right = $('.pg-right');
    const drag = (el, onMove) => {
      el.addEventListener('pointerdown', e => {
        if (e.button !== 0) return;
        e.preventDefault();
        el.setPointerCapture(e.pointerId); el.classList.add('drag'); document.body.classList.add('pg-dragging');
        const move = ev => { onMove(ev); applyLayout(); };
        const up = () => {
          el.releasePointerCapture(e.pointerId); el.classList.remove('drag'); document.body.classList.remove('pg-dragging');
          el.removeEventListener('pointermove', move); el.removeEventListener('pointerup', up); el.removeEventListener('pointercancel', up);
          saveLayout();
        };
        el.addEventListener('pointermove', move); el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
      });
    };
    drag(sv, ev => { const r = grid.getBoundingClientRect(); state.leftPct = clamp(100 * (ev.clientX - r.left) / r.width, 20, 75); });
    drag(sh, ev => { const r = right.getBoundingClientRect(); state.consolePx = clamp(r.bottom - ev.clientY - 4, 90, r.height * 0.7); });
    sv.addEventListener('keydown', e => {
      const k = {ArrowLeft: -2, ArrowRight: 2, Home: -100, End: 100}[e.key];
      if (k === undefined) return;
      e.preventDefault(); state.leftPct = clamp(state.leftPct + k, 20, 75); applyLayout(); saveLayout();
    });
    sh.addEventListener('keydown', e => {
      const k = {ArrowUp: 16, ArrowDown: -16}[e.key];
      if (k === undefined) return;
      e.preventDefault(); state.consolePx += k; applyLayout(); saveLayout();
    });
  }

  function tablistKeys(list, attr, onPick) {
    list.addEventListener('keydown', e => {
      const tabs = [...list.querySelectorAll('[role=tab],[role=radio]')];
      const i = tabs.indexOf(document.activeElement);
      if (i < 0) return;
      let j = null;
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') j = (i + 1) % tabs.length;
      if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') j = (i - 1 + tabs.length) % tabs.length;
      if (e.key === 'Home') j = 0;
      if (e.key === 'End') j = tabs.length - 1;
      if (j === null) return;
      e.preventDefault(); onPick(tabs[j].dataset[attr]);
      const nt = list.querySelector(`[data-${attr}="${tabs[j].dataset[attr]}"]`); if (nt) nt.focus();
    });
    list.addEventListener('click', e => { const b = e.target.closest(`[data-${attr}]`); if (b) onPick(b.dataset[attr]); });
  }

  function setTabSel(list, attr, key) {
    list.querySelectorAll(`[data-${attr}]`).forEach(b => {
      const on = b.dataset[attr] === key;
      b.setAttribute(b.getAttribute('role') === 'radio' ? 'aria-checked' : 'aria-selected', String(on));
      b.tabIndex = on ? 0 : -1;
    });
  }

  function bindWorkspace(ws) {
    bindSplitters();
    tablistKeys($('#pg-ltabs'), 'lt', k => { state.leftTab = k; setTabSel($('#pg-ltabs'), 'lt', k); renderLeft(); });
    tablistKeys($('#pg-ctabs'), 'ct', k => { state.conTab = k; setTabSel($('#pg-ctabs'), 'ct', k); renderConsole(); });
    tablistKeys($('#pg-levels'), 'lv', switchLevel);
    $('#pg-reset').addEventListener('click', resetLevel);
    $('#pg-run').addEventListener('click', run);
    $('#pg-submit').addEventListener('click', () => submit());
    const prev = $('#pg-prev'), next = $('#pg-next');
    if (prev) prev.addEventListener('click', () => go(-1));
    if (next) next.addEventListener('click', () => go(1));
    state.wsKey = PGEditor.makeWorkspaceKeyHandler({onRun: run, onSubmit: () => submit(), onSave: saveNow});
    ws.addEventListener('keydown', state.wsKey);
    state.onVis = () => { if (document.visibilityState === 'hidden') flushAll(true); };
    document.addEventListener('visibilitychange', state.onVis);
    state.onResize = () => { sizeWorkspace(); applyLayout(); };
    window.addEventListener('resize', state.onResize);
  }

  // ------------------------------------------------------------------ left panel
  function renderLeft() {
    const el = $('#pg-left'); if (!el) return;
    if (state.viewer && state.leftTab !== 'reference') { state.viewer.dispose(); state.viewer = null; }
    const {d, level} = state;
    const c = contractOf(d, level);
    el.setAttribute('aria-labelledby', 'lt-' + state.leftTab);
    if (state.leftTab === 'description') {
      const isVar = level === 'variation';
      const stmt = isVar ? d.variation.statement : d.statement;
      const cx = isVar ? d.variation.complexity : d.complexity;
      el.innerHTML = `
        <div class="pg-meta"><span class="tag ${d.difficulty}">${d.difficulty}</span>
          ${d.companies.map(co => `<span class="pill" style="cursor:default">${CO_NAME[co] || esc(co)}</span>`).join('')}
          ${isVar ? `<span class="tag t1">Variation: ${esc(d.variation.title)}</span>` : ''}</div>
        ${md(stmt || '')}
        <h3>Samples</h3>
        ${c.samples.map((s, i) => `<div class="pg-sample"><b>Sample ${i + 1}</b>\n${fmtInput(c, s.input)}\n<b>Output:</b> ${esc(pretty(s.output))}</div>`).join('')}
        <h3>Target complexity</h3><div class="small">Time <code>${esc(cx.time)}</code> · Space <code>${esc(cx.space)}</code></div>
        <h3>Technique</h3><div class="small"><b>${esc(d.group_name)}</b> — ${esc(d.technique || '')}</div>`;
    } else if (state.leftTab === 'hints') {
      const hints = level === 'variation' ? d.variation.hints : d.hints;
      const key = `pg.hints.${d.id}.${level}`;
      const n = clamp(+LS.get(key, 0) || 0, 0, hints.length);
      el.innerHTML = `<h3 style="margin-top:0">Hints${level === 'variation' ? ' (variation)' : ''}</h3>
        ${hints.slice(0, n).map((h, i) => `<div class="pg-hint"><b>Hint ${i + 1}.</b> ${md(h)}</div>`).join('') || '<div class="pg-empty">No hints revealed yet.</div>'}
        ${n < hints.length ? `<button class="btn" id="pg-hint">Show hint ${n + 1} of ${hints.length}</button>` : '<div class="small muted">All hints shown.</div>'}`;
      const b = $('#pg-hint');
      if (b) b.addEventListener('click', () => { LS.set(key, n + 1); renderLeft(); const nb = $('#pg-hint'); if (nb) nb.focus(); });
    } else if (state.leftTab === 'reference') {
      const rk = level === 'variation' ? 'variation' : 'main';
      const code = state.refCode[rk];
      if (code === undefined) {
        if (state.viewer) { state.viewer.dispose(); state.viewer = null; }
        const was = d.progress && d.progress.reference_revealed;
        el.innerHTML = `<h3 style="margin-top:0">Reference solution${rk === 'variation' ? ' (variation)' : ''}</h3>
          <p class="muted small">Try the hints first. Revealing the reference is recorded in your drill progress${was ? ' (you have revealed it before)' : ''}.</p>
          <button class="btn" id="pg-reveal">Reveal reference solution</button>`;
        $('#pg-reveal').addEventListener('click', revealReference);
      } else {
        el.innerHTML = `<div style="display:flex;align-items:center;gap:8px"><h3 style="margin:0;flex:1">Reference solution${rk === 'variation' ? ' (variation)' : ''}</h3>
          <button class="btn" id="pg-copyref">Copy</button></div><div class="pg-ref-box" id="pg-refbox"></div>`;
        if (state.viewer) state.viewer.dispose();
        state.viewer = PGEditor.createViewer($('#pg-refbox'), code);
        $('#pg-copyref').addEventListener('click', () => copyText(code));
      }
    } else {
      const rel = d.related || [];
      el.innerHTML = rel.length ? `<p class="small muted" style="margin-top:0">Problems in the list that use ${d.pattern_ids.map(esc).join(', ')}.</p>
        <table><thead><tr><th>Problem</th><th>Difficulty</th><th>Status</th></tr></thead><tbody>
        ${rel.map(p => `<tr><td><a href="#/problem/${p.id}">${p.id}. ${esc(p.title)}</a>${p.has_tests ? '' : ' <span class="tag t4">stub</span>'}</td>
          <td><span class="tag ${p.difficulty}">${p.difficulty}</span></td><td class="st-${p.status}">${p.status === 'todo' ? '—' : esc(p.status)}</td></tr>`).join('')}
        </tbody></table>` : '<div class="pg-empty">No problems in the list use this pattern yet.</div>';
    }
  }

  function fmtInput(c, input) {
    if (c.kind === 'class') return `<b>ops:</b>  ${esc(pretty(input.ops))}\n<b>args:</b> ${esc(pretty(input.args))}`;
    return c.params.map(p => `<b>${esc(p)} =</b> ${esc(pretty(input[p]))}`).join('\n');
  }

  async function revealReference() {
    if (!confirm('Reveal the reference? This is recorded in your progress.')) return;
    const {d, level} = state, my = state.token;
    try {
      const r = await api(`/api/playground/drill/${dEnc(d.id)}/reference`, {level});
      if (!state || state.token !== my) return;
      state.refCode[level === 'variation' ? 'variation' : 'main'] = r.code;
      if (r.progress) d.progress = r.progress;
      if (r.progress_error) toast('Progress not saved: ' + r.progress_error);
      renderLeft();
    } catch (e) { toast('Reveal failed: ' + e.message); }
  }

  function copyText(t) {
    const ok = () => toast('Copied');
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(t).then(ok, () => fallbackCopy(t));
    fallbackCopy(t);
  }
  function fallbackCopy(t) {
    const ta = document.createElement('textarea'); ta.value = t; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); toast('Copied'); } catch (_) { toast('Copy failed'); }
    ta.remove();
  }

  // ------------------------------------------------------------------ console: Testcase tab
  function renderConsole() {
    const el = $('#pg-con'); if (!el) return;
    el.setAttribute('aria-labelledby', 'ct-' + state.conTab);
    if (state.conTab === 'testcase') renderTestcases(el); else renderResult(el);
  }

  function renderTestcases(el, err) {
    const {d, level} = state;
    const c = contractOf(d, level);
    const cases = state.cases[level];
    const sel = clamp(state.caseSel[level], 0, cases.length - 1);
    state.caseSel[level] = sel;
    const cur = cases[sel];
    el.innerHTML = `
      <div class="pg-cases" role="tablist" aria-label="Testcases">
        ${cases.map((_, i) => `<span class="pg-case" aria-selected="${i === sel}"><button role="tab" aria-selected="${i === sel}" data-case="${i}">Case ${i + 1}</button>${cases.length > 1 ? `<button class="x" data-del="${i}" aria-label="Remove case ${i + 1}">×</button>` : ''}</span>`).join('')}
        <button class="btn" id="pg-add" ${cases.length >= MAX_CASES ? 'disabled' : ''} aria-label="Add a testcase" title="Add a testcase (copy of the last one)">+</button>
        <span class="grow" style="flex:1"></span>
        <button class="btn" id="pg-restore" title="Replace all cases with the drill's samples">Restore samples</button>
      </div>
      ${err ? `<div class="pg-err" role="alert">${esc(err)}</div>` : ''}
      ${fieldsOf(c).map(f => `<div class="pg-field"><label for="tc-${esc(f)}">${esc(f)} =</label>
        <textarea id="tc-${esc(f)}" data-field="${esc(f)}" rows="${f === 'args' || f === 'ops' ? 2 : 1}" spellcheck="false">${esc(cur[f])}</textarea></div>`).join('')}
      <div class="pg-note">Values are JSON. Run computes the expected output for every case with the reference solution.${c.kind === 'class' ? ` ops[0] must be "${esc(c.entry)}".` : ''}</div>`;
    el.querySelectorAll('[data-case]').forEach(b => b.addEventListener('click', () => { state.caseSel[level] = +b.dataset.case; renderTestcases(el); }));
    el.querySelectorAll('[data-del]').forEach(b => b.addEventListener('click', () => {
      cases.splice(+b.dataset.del, 1); state.caseSel[level] = Math.min(sel, cases.length - 1); saveCases(); renderTestcases(el);
    }));
    $('#pg-add').addEventListener('click', () => {
      if (cases.length >= MAX_CASES) return;
      cases.push({...cases[cases.length - 1]}); state.caseSel[level] = cases.length - 1; saveCases(); renderTestcases(el);
    });
    $('#pg-restore').addEventListener('click', () => { state.cases[level] = freshCases(d, level); state.caseSel[level] = 0; saveCases(); renderTestcases(el); });
    el.querySelectorAll('[data-field]').forEach(ta => ta.addEventListener('input', () => {
      cur[ta.dataset.field] = ta.value; ta.removeAttribute('aria-invalid'); saveCases();
    }));
  }
  const saveCases = () => LS.set(casesKey(state, state.level), state.cases[state.level]);

  /** Parse every case; returns {cases} or {error, caseIdx, field}. */
  function parseCases() {
    const c = contractOf(state.d, state.level);
    const out = [];
    const list = state.cases[state.level];
    for (let i = 0; i < list.length; i++) {
      const o = {};
      for (const f of fieldsOf(c)) {
        try { o[f] = JSON.parse(list[i][f]); }
        catch (_) { return {error: `Case ${i + 1} · ${f}: invalid JSON`, caseIdx: i, field: f}; }
      }
      out.push(o);
    }
    return {cases: out};
  }

  // ------------------------------------------------------------------ run / submit
  function setBusy(on, which) {
    state.busy = on;
    const r = $('#pg-run'), s = $('#pg-submit');
    if (!r) return;
    r.disabled = s.disabled = on;
    r.textContent = on && which === 'run' ? 'Running…' : '▶ Run';
    s.textContent = on && which === 'submit' ? 'Submitting…' : '⬆ Submit';
  }

  async function run() {
    if (!state || state.busy || !state.ed) return;
    const p = parseCases();
    if (p.error) {
      state.conTab = 'testcase'; setTabSel($('#pg-ctabs'), 'ct', 'testcase');
      state.caseSel[state.level] = p.caseIdx;
      renderTestcases($('#pg-con'), p.error);
      const ta = document.getElementById('tc-' + p.field);
      if (ta) { ta.setAttribute('aria-invalid', 'true'); ta.focus(); }
      return;
    }
    const c = contractOf(state.d, state.level);
    const same = J(p.cases) === J(c.samples.map(s => s.input));
    const body = {level: state.level, code: state.ed.getValue()};
    if (!same) body.cases = p.cases;
    await execute('run', body);
  }

  async function submit(seed) {
    if (!state || state.busy || !state.ed) return;
    const body = {level: state.level, code: state.ed.getValue(), elapsed_s: clamp(Math.floor((Date.now() - state.t0) / 1000), 0, 86400)};
    if (seed !== undefined && seed !== null) { body.seed = seed; body.count = state.d.random_cases; }
    await execute('submit', body);
  }

  async function execute(mode, body) {
    const my = state.token, level = state.level;
    setBusy(true, mode);
    state.conTab = 'result'; setTabSel($('#pg-ctabs'), 'ct', 'result');
    state.results[level] = {pending: mode};
    renderConsole();
    try {
      const r = await api(`/api/playground/drill/${dEnc(state.id)}/${mode}`, body);
      if (!state || state.token !== my) return;
      state.results[level] = r;
      state.selChip[level] = null;
      if (r.save_error) toast('Server save failed — your code is kept in this browser');
      else if (state.ed && state.ed.getValue(level) === body.code) { state.dirty.delete(level); showSaved(); }
      if (mode === 'submit' && r.progress) {
        state.d.progress = r.progress;
        updateStatus();
        if (r.status === 'accepted') toast('Accepted — drill passed at ' + LEVEL_NAME[level] + ' level');
      }
    } catch (e) {
      if (!state || state.token !== my) return;
      state.results[level] = {status: 'request_error', error: e.message};
    } finally {
      if (state && state.token === my) { setBusy(false); if (state.level === level) renderConsole(); }
    }
  }

  function updateStatus() {
    const p = state.d.progress || {};
    const st = (p.passes || 0) > 0 ? 'passed' : (p.attempts || 0) > 0 ? 'attempted' : 'todo';
    const el = $('#pg-status');
    if (el) { el.className = 'small st-' + st; el.innerHTML = `<span class="st-icon" aria-hidden="true">${ST_ICON[st]}</span> ${st}`; }
  }

  // ------------------------------------------------------------------ console: Result tab
  const HEAD = {
    accepted: ['Accepted', 'pg-ok'], wrong_answer: ['Wrong Answer', 'pg-bad'], runtime_error: ['Runtime Error', 'pg-bad'],
    compile_error: ['Compile Error', 'pg-bad'], timeout: ['Time Limit Exceeded', 'pg-bad'],
    invalid_testcase: ['Invalid Testcase', 'pg-warn'], internal_error: ['Internal Error — not your code', 'pg-warn'],
    request_error: ['Request failed', 'pg-warn'],
  };

  function renderResult(el) {
    const r = state.results[state.level];
    if (!r) { el.innerHTML = '<div class="pg-empty">Run (Ctrl+Enter) checks the samples and your testcases. Submit (Ctrl+\') adds ' + state.d.random_cases + ' seeded random cases and records progress.</div>'; return; }
    if (r.pending) { el.innerHTML = `<div class="pg-empty" role="status">${r.pending === 'run' ? 'Running…' : 'Submitting…'}</div>`; return; }
    const [label, cls] = HEAD[r.status] || [r.status, 'pg-warn'];
    const c = contractOf(state.d, state.level);
    const cases = r.cases || [];
    const isSubmit = r.mode === 'submit';
    let chips = cases;
    if (isSubmit) {
      const fail = cases.find(x => !x.passed && x.kind !== 'sample');
      chips = cases.filter(x => x.kind === 'sample').concat(fail ? [fail] : []);
    }
    let sel = state.selChip[state.level];
    if (sel === null || sel === undefined || !chips.some(x => x.index === sel)) {
      const f = chips.find(x => !x.passed);
      sel = f ? f.index : chips.length ? chips[0].index : null;
    }
    state.selChip[state.level] = sel;
    const chipLabel = x => x.kind === 'random' ? `Random #${x.index - (r.total - (r.count || 0)) + 1} (size ${x.size})` : `Case ${x.index + 1}`;
    const failed = cases.find(x => !x.passed && x.index === r.first_failure) || cases.find(x => !x.passed);
    el.innerHTML = `
      <div class="pg-headline ${cls}" role="status">${esc(label)}</div>
      <div class="pg-rmeta">
        ${r.runtime_ms !== undefined && r.runtime_ms !== null ? `<span>Runtime ${esc(r.runtime_ms)} ms</span>` : ''}
        ${r.wall_ms !== undefined && r.wall_ms !== null ? `<span>Wall ${esc(r.wall_ms)} ms</span>` : ''}
        ${r.total ? `<span>${r.passed}/${r.total} cases passed</span>` : ''}
        ${isSubmit && r.base_seed !== null && r.base_seed !== undefined ? `<span>Seed <code>${esc(String(r.base_seed))}</code> <button class="btn" id="pg-copyseed" style="padding:2px 8px">Copy</button></span>` : ''}
        ${r.status === 'internal_error' && r.internal_stage ? `<span>stage: ${esc(r.internal_stage)}</span>` : ''}
      </div>
      ${r.status === 'internal_error' ? '<div class="small pg-warn">The drill content failed (reference, generator or checker). This was not counted as an attempt. Run <code>py -3 -m playground.validate</code> to see details.</div>' : ''}
      ${r.error ? `<div class="pg-kv"><div>Error</div><pre class="bad">${esc(r.error)}</pre></div>` : ''}
      ${r.timeout_case ? `<div class="small muted">Running when the limit hit: ${esc(r.timeout_case.kind)} case ${r.timeout_case.index + 1}${r.timeout_case.size !== undefined ? ` (size ${r.timeout_case.size})` : ''}</div>` : ''}
      ${isSubmit && r.status === 'accepted' ? `<div class="small pg-ok">All ${r.total} cases passed</div>` : ''}
      ${chips.length ? `<div class="pg-chips" role="group" aria-label="Cases">${chips.map(x =>
        `<button class="pg-chipbtn ${x.passed ? 'pass' : 'fail'}" data-chip="${x.index}" aria-pressed="${x.index === sel}">${x.passed ? '✓' : '✗'} ${esc(chipLabel(x))}</button>`).join('')}</div>` : ''}
      ${isSubmit && failed && !failed.passed && failed.input !== undefined ? actionsHtml(failed) : ''}
      <div id="pg-detail">${sel !== null ? caseDetail(c, cases.find(x => x.index === sel), r) : ''}</div>`;
    el.querySelectorAll('[data-chip]').forEach(b => b.addEventListener('click', () => { state.selChip[state.level] = +b.dataset.chip; renderResult(el); }));
    const cs = $('#pg-copyseed'); if (cs) cs.addEventListener('click', () => copyText(String(r.base_seed)));
    const ua = $('#pg-usecase'); if (ua) ua.addEventListener('click', () => useAsTestcase(failed));
    const rs = $('#pg-reseed'); if (rs) rs.addEventListener('click', () => submit(r.base_seed));
  }

  function actionsHtml(f) {
    const tooBig = f.input_truncated || (f.input_bytes || 0) > 65536;
    return `<div class="pg-actions">
      <button class="btn" id="pg-usecase" ${tooBig ? 'disabled' : ''}>Use as testcase</button>
      <button class="btn" id="pg-reseed">Resubmit with this seed</button>
      ${tooBig ? '<span class="small muted">Too large for a testcase — resubmit with the seed to reproduce.</span>' : ''}</div>`;
  }

  function caseDetail(c, x, r) {
    if (!x) return '';
    if (x.input === undefined) return `<div class="small muted">${x.passed ? 'Passed' : 'Failed'}${x.ms !== undefined ? ` · ${x.ms} ms` : ''}</div>`;
    const kv = (k, v, bad) => `<div class="pg-kv"><div>${esc(k)}</div><pre${bad ? ' class="bad"' : ''}>${esc(v)}</pre></div>`;
    let h = `<div class="small muted">${esc(x.kind)} case${x.seed !== undefined && x.seed !== null ? ` · case seed ${esc(String(x.seed))}` : ''}${x.size !== undefined && x.size !== null ? ` · size ${x.size}` : ''}${x.ms !== undefined ? ` · ${x.ms} ms` : ''} · ${esc(x.status || (x.passed ? 'passed' : 'failed'))}</div>`;
    if (c.kind === 'class' && x.input && Array.isArray(x.input.ops)) {
      const exp = Array.isArray(x.expected) ? x.expected : [], got = Array.isArray(x.got) ? x.got : [];
      const hitLabel = x.status === 'runtime_error' ? 'raised here' : 'first mismatch';
      h += `<div class="pg-kv" style="overflow:auto"><table class="pg-optable"><thead><tr><th>#</th><th>op</th><th>args</th><th>expected</th><th>got</th><th></th></tr></thead><tbody>
        ${x.input.ops.map((op, i) => {
          const hit = !x.passed && x.op_index === i;
          const gv = i < got.length && !(x.status === 'runtime_error' && i >= x.op_index) ? esc(pretty(got[i])) : '—';
          return `<tr class="${hit ? 'hit' : ''}"><td>${i}</td><td>${esc(op)}</td><td>${esc(pretty((x.input.args || [])[i]))}</td><td>${i < exp.length ? esc(pretty(exp[i])) : '—'}</td><td>${gv}</td><td>${hit ? `<b>${hitLabel}</b>` : ''}</td></tr>`;
        }).join('')}</tbody></table></div>`;
      if (x.input_truncated || (x.input && x.input.__truncated__)) h += kv('Input', pretty(x.input));
    } else {
      h += c.kind === 'class' ? kv('Input', pretty(x.input))
        : (x.input && x.input.__truncated__) ? kv('Input', pretty(x.input))
        : c.params.map(p => kv(p + ' =', pretty(x.input[p]))).join('');
      if (x.got !== undefined) h += kv('Output', pretty(x.got), !x.passed);
      if (x.expected !== undefined) h += kv('Expected', pretty(x.expected));
    }
    if (x.reason) h += kv('Reason', x.reason, true);
    if (x.stdout) h += kv('Stdout', x.stdout);
    if (x.error) h += kv('Error', x.error, true);
    return h;
  }

  function useAsTestcase(f) {
    if (!f || f.input === undefined || f.input_truncated) return;
    const c = contractOf(state.d, state.level);
    const list = state.cases[state.level];
    if (list.length >= MAX_CASES) list.splice(0, 1);     // keep within the 20-case cap, drop the oldest
    list.push(caseFromInput(c, f.input));
    state.caseSel[state.level] = list.length - 1;
    saveCases();
    state.conTab = 'testcase'; setTabSel($('#pg-ctabs'), 'ct', 'testcase'); renderConsole();
    toast('Failing input added as Case ' + list.length);
  }

  // ------------------------------------------------------------------ levels, reset, navigation
  function switchLevel(lv) {
    if (!state || lv === state.level || !state.d.levels.includes(lv)) return;
    if (state.dirty.has(state.level)) saveServer(state.level);
    state.level = lv;
    LS.set('pg.level.' + state.id, lv);
    const s = state.session && getSession();
    if (s && s.queue.includes(state.id)) {   // per-drill override; other drills keep the session's level
      s.levels = {...(s.levels || {}), [state.id]: lv};
      LS.set('pg.session', s);
    }
    setTabSel($('#pg-levels'), 'lv', lv);
    if (state.ed) state.ed.setLevel(lv);
    renderLeft(); renderConsole();
  }

  function resetLevel() {
    if (!state || !state.ed) return;
    const L = LEVEL_NAME[state.level];
    if (!confirm(`Reset ${L} code to the starter? Your changes for this level will be lost.`)) return;
    state.ed.setValue(state.level, state.d.starters[state.level] || '');
    markDirty(state.level);
    saveServer(state.level);
    state.ed.focus();
  }

  function go(delta) {
    const s = getSession();
    if (!s) return;
    const np = clamp(s.pos + delta, 0, s.queue.length - 1);
    if (np === s.pos) return;
    s.pos = np; LS.set('pg.session', s);
    location.hash = '#/drill/' + dEnc(s.queue[np]);    // route() -> PG.leave() flushes saves
  }

  // ------------------------------------------------------------------ autosave (FR-6.6)
  function writeLocal(lv) {
    if (!state || !state.ed) return;
    LS.set(`pg.code.${state.id}.${lv}`, {code: state.ed.getValue(lv), saved_at: Date.now()});
  }
  function markDirty(lv) {
    if (!state) return;
    state.dirty.add(lv);
    clearTimeout(state.debounce);
    state.debounce = setTimeout(() => { state && state.dirty.forEach(writeLocal); }, 300);
    clearTimeout(state.idle);
    state.idle = setTimeout(() => { if (state) [...state.dirty].forEach(l => saveServer(l)); }, 5000);
    const s = $('#pg-saved'); if (s) s.textContent = 'Unsaved changes';
  }
  function showSaved() { const s = $('#pg-saved'); if (s && state && !state.dirty.size) s.textContent = 'Saved'; }

  async function saveServer(lv, keepalive) {
    if (!state || !state.ed) return;
    const id = state.id, code = state.ed.getValue(lv), st = state;
    const body = JSON.stringify({level: lv, code});
    if (keepalive) {
      if (body.length > 60000) return;     // keepalive budget; the localStorage copy is the fallback
      try { fetch(`/api/playground/drill/${dEnc(id)}/save`, {method: 'POST', keepalive: true, headers: {'Content-Type': 'application/json'}, body}); } catch (_) { /* ignore */ }
      return;
    }
    try {
      await api(`/api/playground/drill/${dEnc(id)}/save`, {level: lv, code});
      if (state === st && st.ed && st.ed.getValue(lv) === code) { st.dirty.delete(lv); showSaved(); }
    } catch (e) { toast('Server save failed — your code is kept in this browser'); }
  }
  function saveNow() {
    if (!state || !state.ed) return;
    writeLocal(state.level);
    saveServer(state.level).then(() => toast('Saved'));
  }
  function flushAll(keepalive) {
    if (!state || !state.ed) return;
    clearTimeout(state.debounce);
    state.dirty.forEach(writeLocal);
    [...state.dirty].forEach(lv => saveServer(lv, keepalive));
  }

  function leave() {
    TOKEN++;
    if (!state) return;
    const st = state;
    try {
      clearTimeout(st.debounce);
      if (st.ed) {
        st.dirty.forEach(writeLocal);
        [...st.dirty].forEach(lv => saveServer(lv, true));
      }
    } finally {
      clearTimeout(st.idle);
      const ws = $('.pg-ws');
      if (ws && st.wsKey) ws.removeEventListener('keydown', st.wsKey);
      if (st.onVis) document.removeEventListener('visibilitychange', st.onVis);
      if (st.onResize) window.removeEventListener('resize', st.onResize);
      if (st.viewer) st.viewer.dispose();
      if (st.ed) st.ed.dispose();
      state = null;
    }
  }

  // ================================================================== DASHBOARD CARD (FR-8.3)
  function dashboardCard(p) {
    if (!p) return '';
    const pct = (a, b) => (b ? Math.round(100 * a / b) : 0);
    const names = {ds: 'Data Structures', patterns: 'Algorithm Patterns'};
    const topics = Object.values(p.by_topic || {});
    return `<div class="card" style="margin-top:14px"><h3 style="margin:0 0 8px">Playground <a class="small" href="#/playground" style="font-weight:400">open picker →</a></h3>
      <div class="grid g2">
        <div>
          <div class="kpi"><div class="l">Drills passed</div><div class="n">${p.drills_passed} <span class="muted" style="font-size:14px">/ ${p.drills_total}</span></div></div>
          ${Object.entries(p.by_track || {}).map(([t, x]) => `<div class="patrow" style="grid-template-columns:170px 1fr 70px" onclick="location.hash='#/playground'"><b>${esc(names[t] || t)}</b><div class="bar"><i style="width:${pct(x.passed, x.total)}%"></i></div><span class="small">${x.passed}/${x.total}</span></div>`).join('')}
          <h4 style="margin:12px 0 4px" class="muted">Weakest patterns</h4>
          ${(p.weakest || []).map(w => `<div class="patrow" style="grid-template-columns:1fr 120px 60px" onclick="location.hash='#/playground'"><span>${esc(w.name)}</span><div class="bar"><i style="width:${Math.round(100 * w.mastery)}%"></i></div><span class="small">${w.passed}/${w.total}</span></div>`).join('') || '<div class="muted small">—</div>'}
        </div>
        <div style="max-height:360px;overflow:auto">
          <h4 style="margin:0 0 4px" class="muted">By topic</h4>
          ${topics.map(x => `<div class="patrow" style="grid-template-columns:1fr 120px 60px" onclick="location.hash='#/playground'"><span><span class="small muted">${esc(names[x.track] || x.track)} · </span>${esc(x.topic)}</span><div class="bar"><i style="width:${pct(x.passed, x.total)}%"></i></div><span class="small">${x.passed}/${x.total}</span></div>`).join('')}
        </div>
      </div></div>`;
  }

  window.PG = {renderPicker, renderDrill, leave, dashboardCard};
})();
