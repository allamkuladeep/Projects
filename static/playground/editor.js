/* Technique Playground editor: vendored Monaco 0.52.2 + Python indentation rules + key bindings (design §10.2, §10.5).
 *
 * window.PGEditor = {load, create, createViewer, rules, makeWorkspaceKeyHandler}
 *   load()                       -> Promise<monaco> (memoized; rejects on failure or after 15 s)
 *   create(el, opts)             -> Editor wrapper (Monaco when loaded, otherwise a <textarea> fallback)
 *   createViewer(el, code)       -> read-only reference viewer. It registers NO key bindings at all.
 *
 * Key bindings on the main editor use editor.addAction(): same keybinding service and `when` contexts as
 * addCommand(), but Monaco scopes actions to `editorId == <this editor>` and disposes them with the editor.
 * addCommand() keybindings are global and are never disposed, so they would pile up across drill pages and
 * could fire for another editor instance (the reference viewer).
 */
(function () {
  'use strict';
  const VS = '/vendor/monaco-editor-0.52.2/min/vs';
  const LANG = 'pg-python';
  const IND = '    ';

  // ------------------------------------------------------------------ pure rules (shared with the textarea fallback)
  const OUTDENT_RE = /^\s*(?:return\b.*|raise\b.*|break|continue|pass)\s*(?:#.*)?$/;
  // A colon at the end of the line, outside string literals; a `#` inside '...' or "..." is not a comment start.
  const INDENT_RE = /^(?!\s*#)(?:[^#'"]|'(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*")*:\s*(?:#.*)?$/;
  const DEDENT_KW_RE = /^\s*(else|elif\b.*|except\b.*|finally)\s*:\s*$/;
  const OPENERS = {
    elif: ['if', 'elif'],
    else: ['if', 'elif', 'for', 'while', 'try', 'except'],
    except: ['try', 'except'],
    finally: ['try', 'except', 'else'],
  };
  const leadLen = s => s.length - s.replace(/^ +/, '').length;

  /** Indent (number of spaces) for the line after `before` (the text left of the cursor) when Enter is pressed. */
  function enterIndent(before) {
    const cur = leadLen(before);
    if (OUTDENT_RE.test(before)) return Math.max(0, cur - 4);
    if (INDENT_RE.test(before)) return cur + 4;
    return cur;
  }

  /** For a line like `    else:` return the indent it should have (or null when no matching opener is found). */
  function dedentTarget(lines, lineIdx) {
    const m = DEDENT_KW_RE.exec(lines[lineIdx]);
    if (!m) return null;
    const kw = m[1].split(/\b/)[0];
    const openers = OPENERS[kw] || [];
    const cur = leadLen(lines[lineIdx]);
    for (let i = lineIdx - 1; i >= 0; i--) {
      const t = lines[i];
      if (!t.trim()) continue;
      const ind = leadLen(t);
      if (ind > cur) continue;
      const word = (t.trim().match(/^[A-Za-z_]+/) || [''])[0];
      // A matching opener at the keyword's own indent means it is already placed correctly (caller no-ops).
      if (openers.includes(word)) return ind;
      if (ind === cur) continue;     // a body line at the same (over-)indent: keep searching outward
      if (ind === 0) return null;   // reached top level without a match
    }
    return null;
  }

  // ------------------------------------------------------------------ Monaco loading
  let loadP = null;
  let M = null;

  function registerPgPython(monaco, py) {
    const {IndentAction} = monaco.languages;
    monaco.languages.register({id: LANG, extensions: ['.pgpy'], aliases: ['Python (playground)']});
    monaco.languages.setMonarchTokensProvider(LANG, py.language);
    monaco.languages.setLanguageConfiguration(LANG, {
      ...py.conf,
      autoClosingPairs: [{open: '(', close: ')'}, {open: '[', close: ']'}, {open: '{', close: '}'},
        {open: "'", close: "'", notIn: ['string', 'comment']}, {open: '"', close: '"', notIn: ['string', 'comment']}],
      onEnterRules: [
        {beforeText: OUTDENT_RE, action: {indentAction: IndentAction.Outdent}},
        {beforeText: INDENT_RE, action: {indentAction: IndentAction.Indent}},
      ],
    });
    monaco.editor.defineTheme('pg-dark', {
      base: 'vs-dark', inherit: true, rules: [],
      colors: {'editor.background': '#0b0d12', 'editorLineNumber.foreground': '#8b93a7',
        'editorLineNumber.activeForeground': '#e6e8ee', 'editorCursor.foreground': '#e6e8ee'},
    });
  }

  function addCss(href) {
    if (document.querySelector(`link[href="${href}"]`)) return;
    const l = document.createElement('link');
    l.rel = 'stylesheet'; l.href = href; l.setAttribute('data-name', 'vs/editor/editor.main');
    document.head.appendChild(l);
  }

  // Disposing an editor/model with pending delayed work rejects Monaco's internal Delayer promise with a
  // `Canceled` error that nobody awaits. It is expected on navigation; keep it out of the console.
  window.addEventListener('unhandledrejection', e => {
    const r = e.reason;
    if (r && r.name === 'Canceled' && r.message === 'Canceled') e.preventDefault();
  });

  function load() {
    if (loadP) return loadP;
    loadP = new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error('timed out loading Monaco')), 15000);
      const fail = e => { clearTimeout(timer); reject(e instanceof Error ? e : new Error(String(e && e.message || e))); };
      const done = m => { clearTimeout(timer); M = m; resolve(m); };
      addCss(VS + '/editor/editor.main.css');
      window.MonacoEnvironment = {
        getWorkerUrl: () => 'data:text/javascript;charset=utf-8,' + encodeURIComponent(
          "self.MonacoEnvironment={baseUrl:'" + location.origin + "/vendor/monaco-editor-0.52.2/min/'};" +
          "importScripts('" + location.origin + "/vendor/monaco-editor-0.52.2/min/vs/base/worker/workerMain.js');"),
      };
      const boot = () => {
        try {
          window.require.config({paths: {vs: VS}});
          window.require(['vs/editor/editor.main'], () => {
            window.require(['vs/basic-languages/python/python'], py => {
              try { registerPgPython(window.monaco, py); done(window.monaco); } catch (e) { fail(e); }
            }, fail);
          }, fail);
        } catch (e) { fail(e); }
      };
      if (window.require && window.require.config && window.monaco) return done(window.monaco);
      if (window.require && window.require.config) return boot();
      const s = document.createElement('script');
      s.src = VS + '/loader.js';
      s.onload = boot;
      s.onerror = () => fail(new Error('could not load ' + s.src));
      document.head.appendChild(s);
    });
    return loadP;
  }

  // ------------------------------------------------------------------ Monaco editor-level rules
  /** Tab: empty selection -> exactly 4 spaces; single-line selection -> replaced by 4 spaces; multi-line -> indent lines. */
  function tab(editor) {
    const sels = editor.getSelections() || [];
    if (sels.some(s => s.startLineNumber !== s.endLineNumber)) {
      editor.trigger('keyboard', 'editor.action.indentLines', null);
      return true;
    }
    const sorted = sels.map((s, i) => ({s, i})).sort((a, b) =>
      a.s.startLineNumber - b.s.startLineNumber || a.s.startColumn - b.s.startColumn);
    const edits = [], after = new Array(sels.length);
    let line = -1, shift = 0;
    for (const {s, i} of sorted) {
      if (s.startLineNumber !== line) { line = s.startLineNumber; shift = 0; }
      edits.push({range: new M.Range(s.startLineNumber, s.startColumn, s.endLineNumber, s.endColumn), text: IND, forceMoveMarkers: true});
      const col = s.startColumn + shift + 4;
      after[i] = new M.Selection(line, col, line, col);
      shift += 4 - (s.endColumn - s.startColumn);
    }
    editor.pushUndoStop();
    editor.executeEdits('pg-tab', edits, after);
    editor.pushUndoStop();
    return true;
  }

  /** Backspace in leading whitespace: delete back to the previous multiple of 4. Returns true only when it edited. */
  function backspace(editor) {
    const sels = editor.getSelections() || [];
    if (sels.length !== 1 || !sels[0].isEmpty()) return false;
    const pos = sels[0].getPosition();
    const col0 = pos.column - 1;
    if (col0 <= 0) return false;
    const text = editor.getModel().getLineContent(pos.lineNumber);
    if (!/^ +$/.test(text.slice(0, col0))) return false;
    const target = Math.floor((col0 - 1) / 4) * 4;
    editor.pushUndoStop();
    editor.executeEdits('pg-bs', [{range: new M.Range(pos.lineNumber, target + 1, pos.lineNumber, pos.column), text: ''}],
      [new M.Selection(pos.lineNumber, target + 1, pos.lineNumber, target + 1)]);
    editor.pushUndoStop();
    return true;
  }

  const EDITOR_OPTIONS = {
    language: LANG, theme: 'pg-dark', automaticLayout: true, fontSize: 14,
    fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace',
    tabSize: 4, insertSpaces: true, detectIndentation: false, useTabStops: true, autoIndent: 'full',
    autoClosingBrackets: 'always', autoClosingQuotes: 'always', autoClosingOvertype: 'auto', autoSurround: 'languageDefined',
    matchBrackets: 'always', lineNumbers: 'on', minimap: {enabled: false}, scrollBeyondLastLine: false,
    quickSuggestions: false, suggestOnTriggerCharacters: false, wordBasedSuggestions: 'off', tabCompletion: 'off',
    renderWhitespace: 'selection', bracketPairColorization: {enabled: true}, guides: {indentation: true},
    padding: {top: 8}, fixedOverflowWidgets: true,
  };

  /**
   * opts: {values: {level: code}, level, onRun, onSubmit, onSave, onChange(level)}
   * Returns {kind, editor, level, getValue(level?), setValue(level, code), setLevel(level), focus(), layout(), dispose(),
   *          handlers: {tab, backspace}, actionIds: {run, submit, save}}
   */
  function create(el, opts) {
    if (!M) return createFallback(el, opts, false);
    const models = {};
    const subs = [];
    for (const [lv, code] of Object.entries(opts.values)) {
      const m = M.editor.createModel(String(code).replace(/\t/g, IND), LANG);
      m.updateOptions({tabSize: 4, indentSize: 4, insertSpaces: true, trimAutoWhitespace: true});
      m.setEOL(M.editor.EndOfLineSequence.LF);     // Windows would default to CRLF
      models[lv] = m;
      subs.push(m.onDidChangeContent(e => {
        // Monaco only auto-closes brackets on lines that are already tokenized; background tokenization can lag
        // behind fast typing right after Enter, so tokenize synchronously (drill files are small).
        // (`model.tokenization` is internal in 0.52, hence the guard; without it typing still works, just without
        // the synchronous catch-up.)
        try {
          const ln = e.changes.length ? Math.min(m.getLineCount(), e.changes[0].range.startLineNumber + 1) : 1;
          if (m.tokenization && m.tokenization.forceTokenization) m.tokenization.forceTokenization(ln);
        } catch (_) { /* tokenizer busy/disposed */ }
        if (w.level === lv && opts.onChange) opts.onChange(lv);
        autoDedent(m, e);
      }));
    }
    el.classList.add('pg-main-editor');
    const editor = M.editor.create(el, {...EDITOR_OPTIONS, model: models[opts.level]});
    const {KeyMod, KeyCode} = M;
    const ctxEdit = 'editorTextFocus && !editorReadonly';
    const handlers = {
      tab: () => tab(editor),
      backspace: () => { if (!backspace(editor)) editor.trigger('keyboard', 'deleteLeft', null); },
    };
    const act = (id, label, keybinding, run, ctx) => {
      subs.push(editor.addAction({id, label, keybindings: [keybinding], keybindingContext: ctx, run}));
      return editor.getId() + ':' + id;
    };
    act('pg.tab', 'Indent (4 spaces)', KeyCode.Tab, handlers.tab,
      ctxEdit + ' && !editorTabMovesFocus && !inSnippetMode && !suggestWidgetVisible');
    act('pg.backspace', 'Delete left (indent aware)', KeyCode.Backspace, handlers.backspace, ctxEdit + ' && !suggestWidgetVisible');
    const actionIds = {
      run: act('pg.run', 'Run code', KeyMod.CtrlCmd | KeyCode.Enter, () => opts.onRun && opts.onRun()),
      submit: act('pg.submit', 'Submit code', KeyMod.CtrlCmd | KeyCode.Quote, () => opts.onSubmit && opts.onSubmit()),
      save: act('pg.save', 'Save code', KeyMod.CtrlCmd | KeyCode.KeyS, () => opts.onSave && opts.onSave()),
      comment: act('pg.comment', 'Toggle line comment', KeyMod.CtrlCmd | KeyCode.Slash,
        () => editor.trigger('keyboard', 'editor.action.commentLine', null), ctxEdit),
    };
    // pasted tabs become 4 spaces
    subs.push(editor.onDidPaste(e => {
      const m = editor.getModel();
      if (!m || !e.range) return;
      const t = m.getValueInRange(e.range);
      if (t.includes('\t')) editor.executeEdits('pg-paste', [{range: e.range, text: t.replace(/\t/g, IND)}]);
    }));

    function autoDedent(model, e) {
      if (e.isUndoing || e.isRedoing || e.changes.length !== 1 || e.changes[0].text !== ':') return;
      const ln = e.changes[0].range.startLineNumber;
      setTimeout(() => {
        if (model.isDisposed() || ln > model.getLineCount()) return;
        const lines = model.getLinesContent();
        const target = dedentTarget(lines, ln - 1);
        const cur = leadLen(lines[ln - 1]);
        if (target === null || target >= cur) return;
        const ed = editor.getModel() === model ? editor : null;
        const edit = [{range: new M.Range(ln, 1, ln, cur + 1), text: ' '.repeat(target)}];
        if (ed) {
          const p = ed.getPosition();
          ed.pushUndoStop();
          ed.executeEdits('pg-dedent', edit, p && p.lineNumber === ln
            ? [new M.Selection(ln, Math.max(1, p.column - (cur - target)), ln, Math.max(1, p.column - (cur - target)))] : undefined);
          ed.pushUndoStop();
        } else {
          model.pushEditOperations([], edit, () => null);
        }
      }, 0);
    }

    const w = {
      kind: 'monaco', editor, models, level: opts.level, handlers, actionIds,
      getValue: lv => models[lv || w.level].getValue(M.editor.EndOfLinePreference.LF),
      setValue: (lv, code) => {
        const m = models[lv];
        m.pushEditOperations([], [{range: m.getFullModelRange(), text: String(code).replace(/\t/g, IND)}], () => null);
      },
      setLevel: lv => { if (!models[lv]) return; w.level = lv; editor.setModel(models[lv]); editor.focus(); },
      focus: () => editor.focus(),
      layout: () => editor.layout(),
      dispose: () => {
        subs.forEach(s => { try { s.dispose(); } catch (_) { /* already gone */ } });
        editor.dispose();
        Object.values(models).forEach(m => m.dispose());
      },
    };
    return w;
  }

  // ------------------------------------------------------------------ textarea fallback (Monaco unavailable)
  function createFallback(el, opts, banner = true) {
    el.innerHTML = `${banner || !M ? '<div class="pg-ed-banner" role="status">Editor failed to load from /vendor — using plain editor.</div>' : ''}` +
      '<textarea class="pg-ed-fallback" spellcheck="false" aria-label="Code editor"></textarea>';
    el.classList.add('pg-main-editor');
    const ta = el.querySelector('textarea');
    const values = {...opts.values};
    for (const k of Object.keys(values)) values[k] = String(values[k]).replace(/\t/g, IND);
    const w = {kind: 'textarea', editor: null, level: opts.level, handlers: {}, actionIds: {}};
    ta.value = values[opts.level];
    const changed = () => { values[w.level] = ta.value; if (opts.onChange) opts.onChange(w.level); };
    const setRange = (text, a, b, selA, selB) => {
      ta.setRangeText(text, a, b);
      ta.selectionStart = selA; ta.selectionEnd = selB === undefined ? selA : selB;
      changed();
    };
    const lineStart = i => ta.value.lastIndexOf('\n', i - 1) + 1;
    const PAIRS = {'(': ')', '[': ']', '{': '}', "'": "'", '"': '"'};
    ta.addEventListener('input', changed);
    ta.addEventListener('keydown', e => {
      const v = ta.value, s = ta.selectionStart, en = ta.selectionEnd;
      const mod = (e.ctrlKey || e.metaKey) && !e.altKey;
      if (mod && e.key === 'Enter') { e.preventDefault(); return opts.onRun && opts.onRun(); }
      if (mod && e.key === "'") { e.preventDefault(); return opts.onSubmit && opts.onSubmit(); }
      if (mod && e.key.toLowerCase() === 's') { e.preventDefault(); return opts.onSave && opts.onSave(); }
      if (mod && e.key === '/') {
        e.preventDefault();
        const a = lineStart(s), b = v.indexOf('\n', en) < 0 ? v.length : v.indexOf('\n', en);
        const lines = v.slice(a, b).split('\n');
        const all = lines.filter(l => l.trim()).every(l => /^\s*#/.test(l));
        const out = lines.map(l => !l.trim() ? l : all ? l.replace(/^(\s*)# ?/, '$1') : l.replace(/^(\s*)/, '$1# ')).join('\n');
        return setRange(out, a, b, a, a + out.length);
      }
      if (e.key === 'Tab' && !mod) {
        e.preventDefault();
        const multi = v.slice(s, en).includes('\n');
        if (!e.shiftKey && !multi) return setRange(IND, s, en, s + 4);
        const a = lineStart(s), b = v.indexOf('\n', en) < 0 ? v.length : v.indexOf('\n', en);
        const lines = v.slice(a, b).split('\n');
        const out = lines.map(l => e.shiftKey ? l.replace(/^ {1,4}/, '') : (l ? IND + l : l)).join('\n');
        return setRange(out, a, b, a, a + out.length);
      }
      if (e.key === 'Enter' && !mod && !e.shiftKey) {
        e.preventDefault();
        const n = enterIndent(v.slice(lineStart(s), s));
        return setRange('\n' + ' '.repeat(n), s, en, s + 1 + n);
      }
      if (e.key === 'Backspace' && s === en && s > 0) {
        const a = lineStart(s), before = v.slice(a, s);
        if (/^ +$/.test(before)) {
          e.preventDefault();
          const target = Math.floor((before.length - 1) / 4) * 4;
          return setRange('', a + target, s, a + target);
        }
        if (PAIRS[v[s - 1]] && v[s] === PAIRS[v[s - 1]]) { e.preventDefault(); return setRange('', s - 1, s + 1, s - 1); }
      }
      if (!mod && PAIRS[e.key] && s === en) { e.preventDefault(); return setRange(e.key + PAIRS[e.key], s, en, s + 1); }
      if (!mod && [')', ']', '}', "'", '"'].includes(e.key) && s === en && v[s] === e.key) {
        e.preventDefault(); ta.selectionStart = ta.selectionEnd = s + 1;
      }
    });
    ta.addEventListener('paste', () => setTimeout(() => {
      if (ta.value.includes('\t')) { const p = ta.selectionStart; ta.value = ta.value.replace(/\t/g, IND); ta.selectionStart = ta.selectionEnd = p; changed(); }
    }, 0));
    Object.assign(w, {
      getValue: lv => (lv && lv !== w.level ? values[lv] : ta.value),
      setValue: (lv, code) => { values[lv] = String(code).replace(/\t/g, IND); if (lv === w.level) { ta.value = values[lv]; changed(); } },
      setLevel: lv => { values[w.level] = ta.value; w.level = lv; ta.value = values[lv]; ta.focus(); },
      focus: () => ta.focus(), layout: () => {}, dispose: () => { el.innerHTML = ''; },
    });
    return w;
  }

  // ------------------------------------------------------------------ read-only reference viewer (no key bindings)
  function createViewer(el, code) {
    if (!M) {
      el.innerHTML = '';
      const pre = document.createElement('pre');
      pre.className = 'pg-ref-pre';
      pre.textContent = code;
      el.appendChild(pre);
      return {kind: 'pre', dispose: () => { el.innerHTML = ''; }};
    }
    const model = M.editor.createModel(code, LANG);
    const editor = M.editor.create(el, {model, readOnly: true, domReadOnly: true, language: LANG, theme: 'pg-dark',
      automaticLayout: true, minimap: {enabled: false}, lineNumbers: 'on', scrollBeyondLastLine: false, fontSize: 13});
    return {kind: 'monaco', editor, dispose: () => { editor.dispose(); model.dispose(); }};
  }

  /** Workspace-level shortcut listener (bubble phase, never on document). Keys inside the main editor are handled
   *  only by its own key bindings; the read-only viewer has none, so its Ctrl+Enter / Ctrl+' reach this listener. */
  function makeWorkspaceKeyHandler(h) {
    return function onWsKey(e) {
      if (e.defaultPrevented || (e.target && e.target.closest && e.target.closest('.pg-main-editor'))) return;
      if (!(e.ctrlKey || e.metaKey) || e.altKey) return;
      if (e.key === 'Enter') { e.preventDefault(); h.onRun && h.onRun(); }
      else if (e.key === "'") { e.preventDefault(); h.onSubmit && h.onSubmit(); }
      else if (e.key && e.key.toLowerCase() === 's') { e.preventDefault(); h.onSave && h.onSave(); }
    };
  }

  window.PGEditor = {
    load, create, createViewer, makeWorkspaceKeyHandler,
    get monaco() { return M; },
    rules: {languageId: LANG, tab, backspace, enterIndent, dedentTarget, OUTDENT_RE, INDENT_RE},
  };
})();
