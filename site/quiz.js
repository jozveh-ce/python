/* Local reader preferences, no account or network activity. */
(() => {
  'use strict';
  const root = document.documentElement;
  const body = document.body;
  const one = (selector, el = document) => el.querySelector(selector);
  const many = (selector, el = document) => [...el.querySelectorAll(selector)];
  const fa = value => String(value).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]);
  const storage = {
    get(name, fallback) {
      try { return JSON.parse(localStorage.getItem('jozveh.' + name)) ?? fallback; }
      catch { return fallback; }
    },
    put(name, value) {
      try { localStorage.setItem('jozveh.' + name, JSON.stringify(value)); }
      catch { /* Private browser sessions may disable storage. */ }
    }
  };
  const theme = one('#mode');
  function applyMode() {
    const night = root.dataset.mode !== 'day';
    theme.textContent = night ? '☀ روشن' : '☾ تیره';
    theme.setAttribute('aria-label', night ? 'تغییر به زمینهٔ روشن' : 'تغییر به زمینهٔ تیره');
    many('img[data-night]').forEach(img => { img.src = night ? img.dataset.night : img.dataset.day; });
  }
  theme.addEventListener('click', () => {
    root.dataset.mode = root.dataset.mode === 'day' ? 'night' : 'day';
    storage.put('mode', root.dataset.mode);
    applyMode();
  });
  applyMode();
  const course = body.dataset.course;
  const progressKey = course + '.done';
  const done = new Set(storage.get(progressKey, []));
  const here = body.dataset.id;
  const finish = one('.finish');
  function updateProgress() {
    many('[data-lesson]').forEach(link => link.classList.toggle('done', done.has(link.dataset.lesson)));
    if (finish) {
      finish.textContent = done.has(here) ? '✓ خوانده‌ام · لغو علامت' : 'خواندن این درس را تمام کردم';
      finish.setAttribute('aria-pressed', String(done.has(here)));
    }
    const count = one('#count');
    if (count) {
      const total = Number(body.dataset.number);
      const n = many('.block a.done').length;
      count.textContent = `${fa(n)} از ${fa(total)} درس را خوانده‌اید`;
      one('.meter span').style.width = `${100*n/total}%`;
    }
  }
  updateProgress();
  if (here) {
    storage.put(course + '.last', here);
    finish.addEventListener('click', () => {
      if (done.has(here)) done.delete(here);
      else done.add(here);
      storage.put(progressKey, [...done]);
      updateProgress();
    });
    const bar = one('.stripe');
    const measure = () => {
      const available = root.scrollHeight - innerHeight;
      bar.style.width = `${Math.min(100, Math.max(0, 100 * scrollY / Math.max(1, available)))}%`;
    };
    addEventListener('scroll', measure, {passive: true});
    addEventListener('resize', measure);
    measure();
    const anchors = many('.rail a[href^="#"]');
    const sections = anchors.map(a => document.getElementById(a.hash.slice(1)));
    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(entries => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          anchors.forEach(link => link.removeAttribute('aria-current'));
          anchors[sections.indexOf(entry.target)].setAttribute('aria-current', 'location');
        }
      }, {rootMargin: '-10% 0px -55% 0px'});
      sections.forEach(target => { if (target) observer.observe(target); });
    }
  } else if (one('#resume')) {
    const last = storage.get(course + '.last', null);
    const lessons = many('.block a[data-lesson]');
    const lastLink = lessons.find(el => el.dataset.lesson === last);
    if (lastLink) {
      const pos = lessons.indexOf(lastLink);
      const resume = done.has(last) ? lessons.slice(pos + 1).find(el => !el.classList.contains('done')) || lastLink : lastLink;
      const link = one('#resume');
      link.href = resume.href;
      link.textContent = `ادامهٔ مسیر · ${one('.name', resume).textContent} ←`;
      link.hidden = false;
    }
    const normalize = x => x.toLowerCase().replace(/ي/g,'ی').replace(/ك/g,'ک').replace(/[۰-۹]/g,d=>'۰۱۲۳۴۵۶۷۸۹'.indexOf(d)).replace(/[\s\u200cـ،,٫.\-_:]/gu, '');
    const field = one('#search');
    const search = () => {
      const term = normalize(field.value);
      let n = 0;
      many('.block').forEach(block => {
        let count = 0;
        const section = one('h3', block).textContent;
        many('li', block).forEach(row => {
          const matched = normalize(section + ' ' + row.textContent + ' ' + row.dataset.keywords).includes(term);
          row.hidden = !matched;
          if (matched) count++;
        });
        block.hidden = !count;
        n += count;
      });
      one('#empty').hidden = n !== 0;
    };
    field.addEventListener('input', search);
    if (location.hash === '#setup') one('#setup').open = true;
    if (location.hash === '#practice') one('#practice').open = true;
    many('a[href="#setup"]').forEach(a => a.addEventListener('click', () => {one('#setup').open = true;}));
  }
  const dialog = one('dialog');
  if (dialog?.showModal) {
    many('article img, .zoom img').forEach(img => {
      img.tabIndex = 0;
      img.setAttribute('role','button');
      const view = () => {
        one('img', dialog).src = img.currentSrc || img.src;
        one('img', dialog).alt = img.alt;
        one('.modal-link',dialog).href = img.currentSrc || img.src;
        one('span', dialog).textContent = img.alt;
        dialog.showModal();
      };
      img.addEventListener('click', view);
      img.addEventListener('keydown', ev => {
        if (ev.key === ' ' || ev.key === 'Enter') {
          ev.preventDefault();
          view();
        }
      });
    });
    one('button',dialog).addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', ev => { if (ev.target === dialog) dialog.close(); });
  }
  many('.copy').forEach(btn => {
    btn.addEventListener('click', async () => {
      const code = one('pre', btn.closest('.codebox'));
      try {
        await navigator.clipboard.writeText(code.textContent);
        btn.textContent = 'کپی شد ✓';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(code);
        getSelection().removeAllRanges();
        getSelection().addRange(range);
        btn.textContent = 'متن انتخاب شد';
      }
      setTimeout(() => {btn.textContent = 'کپی کد';}, 2000);
    });
  });
  async function digest(scope, number, answer) {
    const bytes = new TextEncoder().encode(`jozveh:${scope}:${number}:${answer}`);
    const result = await crypto.subtle.digest('SHA-256', bytes);
    return [...new Uint8Array(result)].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 16);
  }
  many('.quiz').forEach(quiz => {
    const fields = many('fieldset', quiz);
    const score = one('.score', quiz);
    const submit = one('.grade', quiz);
    const scope = quiz.dataset.id || here;
    const keys = JSON.parse(quiz.dataset.keys);
    const guide = one(scope === here ? '.lesson-explanations' : '.exam-explanations');
    const why = guide ? many('details p', guide).filter(p => /^(پرسش|سناریوی) [۱-۹]:/.test(p.textContent.trim())) : [];
    function explain(report, i) {
      if (why.length !== fields.length) return;
      const drawer = document.createElement('details');
      drawer.className = 'bench-reason';
      const label = document.createElement('summary');
      label.textContent = 'چرا؟ توضیح همین سؤال';
      drawer.append(label, why[i].cloneNode(true));
      report.append(drawer);
    }
    let revision = 0;
    if (!window.crypto?.subtle) {
      score.textContent = 'در این مرورگر پاسخ تشریحی زیر آزمون را بخوانید.';
      submit.disabled = true;
      return;
    }
    function clear() {
      revision++;
      submit.disabled = false;
      score.textContent = '';
    }
    fields.forEach(row => row.addEventListener('change', () => {
      clear();
      one('.result', row).textContent = '';
      one('.result', row).className = 'result';
    }));
    submit.addEventListener('click', async () => {
      const token = ++revision;
      submit.disabled = true;
      const selected = fields.map(row => one('input:checked',row)?.value);
      const validity = await Promise.all(selected.map(async (v,i) => v && (await digest(scope,i+1,v)) === keys[i]));
      if (revision !== token) return;
      let correct = 0;
      fields.forEach((row, i) => {
        const report = one('.result',row);
        const ok = validity[i];
        report.className = 'result ' + (!selected[i] ? '' : ok ? 'yes' : 'no');
        report.textContent = !selected[i] ? 'بی‌پاسخ' : ok ? '✓ درست' : 'هنوز نه؛ یک بار دیگر فکر کنید.';
        if (selected[i]) explain(report, i);
        if (ok) correct++;
      });
      score.textContent = `امتیاز: ${fa(correct)} از ${fa(fields.length)}`;
      submit.disabled = false;
    });
    one('.reset', quiz).addEventListener('click', () => {
      clear();
      fields.forEach(row => {
        many('input',row).forEach(input => {input.checked=false;});
        const msg = one('.result',row);
        msg.textContent = '';
        msg.className = 'result';
      });
    });
  });
  // The first stage is checked locally. The other two are self-assessment.
  const benchKey = id => `${course}.bench.1.${id}`;
  function readBench(id) {
    const stored = storage.get(benchKey(id), []);
    return [0, 1, 2].map(i => Array.isArray(stored) && stored[i] === true);
  }
  const bench = one('.bench-form');
  if (bench) {
    const guess = one('#guess', bench);
    const message = one('#guess-response', bench);
    const boxes = many('input[type=checkbox]', bench);
    const state = readBench(here);
    const normalize = value => value.trim()
      .replace(/[۰-۹]/g, d => '۰۱۲۳۴۵۶۷۸۹'.indexOf(d))
      .replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d))
      .replace(/^0+(?=\d)/, '');
    function refreshBench() {
      const total = state.filter(Boolean).length;
      const meter = one('.bench-steps', bench);
      meter.textContent = `${fa(total)} از ۳ مرحله${total === 3 ? ' · کامل شد ✓' : ''}`;
      meter.dataset.level = total;
      boxes.forEach((box, i) => { box.checked = state[i + 1]; });
      storage.put(benchKey(here), state);
    }
    function feedback(text, status) {
      message.dataset.status = status;
      message.textContent = text;
    }
    if (state[0]) feedback('مرحلهٔ اول را قبلاً درست حل کرده‌اید.', 'ok');
    boxes.forEach((box, i) => {
      box.addEventListener('change', () => {
        state[i + 1] = box.checked;
        refreshBench();
      });
    });
    guess.addEventListener('input', () => {
      feedback('', '');
      guess.removeAttribute('aria-invalid');
    });
    bench.addEventListener('submit', event => {
      event.preventDefault();
      const value = normalize(guess.value);
      if (!/^\d+$/.test(value)) {
        feedback('یک عدد صحیح نامنفی بنویسید، بدون واحد یا علامت.', 'retry');
        guess.setAttribute('aria-invalid', 'true');
        guess.focus();
        return;
      }
      const correct = value === bench.dataset.answer;
      state[0] = correct;
      feedback(correct ? 'درست است. حالا با دلیل نشان دهید چرا.' : `دوباره امتحان کنید. ${bench.dataset.hint}`, correct ? 'ok' : 'retry');
      refreshBench();
    });
    one('.bench-reset', bench).addEventListener('click', () => {
      state.fill(false);
      guess.value = '';
      guess.removeAttribute('aria-invalid');
      feedback('این کارگاه از نو شروع شد.', '');
      refreshBench();
      guess.focus();
    });
    refreshBench();
  }
  const menu = one('.bench-menu');
  if (menu) {
    const toggleTarget = () => {
      if (location.hash === '#workshops') menu.open = true;
    };
    const showProgress = () => {
      const links = many('.bench-link', menu);
      let finished = 0;
      links.forEach(link => {
        const count = readBench(link.dataset.benchId).filter(Boolean).length;
        const complete = count === 3;
        if (complete) finished++;
        one('small', link).textContent = complete ? 'کامل ✓' : count ? `${fa(count)} از ۳` : 'شروع ←';
        link.classList.toggle('bench-done', complete);
      });
      one('.bench-count', menu).textContent = `${fa(finished)} از ${fa(links.length)} کامل شده`;
    };
    toggleTarget();
    showProgress();
    window.addEventListener('hashchange', toggleTarget);
    window.addEventListener('pageshow', showProgress);
    window.addEventListener('storage', showProgress);
  }
})();
