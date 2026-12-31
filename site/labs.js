/* Small, local-only visual experiments. No code interpreter, analytics or network. */
(() => {
  'use strict';
  const lesson = document.body.dataset.id;
  const demos = {
    '1.1': [3, 'ورودی را عوض کنید', greeting],
    '1.4': [2, 'کدام شرط برنده می‌شود؟', branches],
    '2.1': [2, 'اجرای گام‌به‌گام for', iteration],
    '8.1': [2, 'جمع روی کدام Axis؟', axes],
    '8.3': [2, 'خط را به چهار نقطه نزدیک کنید', fit],
    '10.3': [1, 'Threshold و هزینهٔ ۱۰ تصمیم', threshold]
  };
  if (document.body.dataset.course !== 'python' || !demos[lesson]) return;
  const [position, title, start] = demos[lesson];
  let target = document.querySelectorAll('article .codebox')[position - 1];
  if (!target) return;
  while (target.nextElementSibling?.matches('.output')) target = target.nextElementSibling;
  const area = document.createElement('section');
  area.className = 'demo';
  area.setAttribute('aria-label', title);
  area.innerHTML = `<div class="demo-top"><b>آزمایش کوتاه</b><small>شبیه‌سازی در مرورگر · بدون اجرای Python</small></div>
    <h3>${title}</h3><div class="experiment"></div>`;
  target.after(area);
  const box = area.querySelector('.experiment');
  const el = selector => box.querySelector(selector);
  const fa = value => String(value).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[d]).replace('.', '٫');
  start();

  function greeting() {
    box.innerHTML = `<p>به‌جای نام، یک واژه یا عدد نمونه بنویسید. اگر ورودی خالی باشد چه می‌بینید؟</p>
      <label>ورودی آزمایشی <input type="text" id="demo-name" value="مینا" dir="auto" autocomplete="off" maxlength="32"></label>
      <div class="value-card"><span>مقدار Variable <code>student</code></span><b dir="ltr" class="literal"></b></div>
      <div class="value-card"><span>خروجی چاپ</span><strong class="greet" aria-live="polite"></strong></div>
      <small>ورودی ذخیره یا ارسال نمی‌شود. عدد هم در این مرحله متن است.</small>`;
    const field = el('input');
    function refresh() {
      el('.literal').textContent = JSON.stringify(field.value);
      el('.greet').textContent = 'خوش آمدی ' + field.value;
    }
    field.addEventListener('input', refresh);
    refresh();
  }

  function branches() {
    box.innerHTML = `<p>نمره را درست روی ۱۰ یا ۱۷ و سپس بیرون از بازه بگذارید.</p>
      <label>نمره <strong class="grade-label"></strong><input type="range" min="-1" max="21" value="16" step="1" dir="ltr"></label>
      <div class="options">
        <div><code>if not valid:</code>خارج از بازه</div><div><code>elif grade &gt;= 17:</code>ممتاز</div>
        <div><code>elif grade &gt;= 10:</code>قبول</div><div><code>else:</code>نیاز به تلاش بیشتر</div>
      </div><output aria-live="polite"></output>`;
    function refresh() {
      const grade = Number(el('input').value);
      el('.grade-label').textContent = fa(grade);
      const index = grade < 0 || grade > 20 ? 0 : grade >= 17 ? 1 : grade >= 10 ? 2 : 3;
      box.querySelectorAll('.options div').forEach((div, i) => div.classList.toggle('active', i === index));
      const statuses = ['خارج از بازه','ممتاز','قبول','نیاز به تلاش بیشتر'];
      el('output').textContent = `حالت ${fa(index+1)} انتخاب شد: ${statuses[index]}.`;
    }
    el('input').addEventListener('input', refresh);
    refresh();
  }

  function iteration() {
    const costs = [12, 8, 5];
    let i = 0;
    box.innerHTML = `<p>اول جمع بعدی را حدس بزنید. هر بار که دکمه را می‌زنید فقط یک خرید ثبت می‌شود.</p>
      <div class="picks" dir="ltr">${costs.map(x=>`<span>${x}</span>`).join('')}</div>
      <div class="value-card"><span>مجموع تا اینجا</span><strong class="total"></strong></div>
      <div class="buttons"><button type="button" class="step-demo">دور بعد</button><button type="button" class="restart-demo">از اول</button></div>
      <output aria-live="polite"></output>`;
    function refresh() {
      const total = costs.slice(0,i).reduce((a,b)=>a+b, 0);
      box.querySelectorAll('.picks span').forEach((node,k)=>{
        node.classList.toggle('active', k<i);
        node.textContent = (k<i ? '✓ ' : '')+costs[k];
      });
      el('.total').textContent = `${fa(total)} هزار تومان`;
      el('.step-demo').disabled = i>=costs.length;
      el('output').textContent = i===costs.length ? 'پایان Loop؛ جمع نهایی ۲۵ است.' : `خرید بعدی: ${fa(costs[i])} هزار تومان`;
    }
    el('.step-demo').addEventListener('click', ()=>{
      i = Math.min(i + 1, costs.length);
      refresh();
    });
    el('.restart-demo').addEventListener('click', ()=>{
      i = 0;
      refresh();
    });
    refresh();
  }

  function axes() {
    box.innerHTML = `<p>هر سطر یک نفر و هر ستون یک روز است. با تغییر Axis ببینید کدام بُعد باقی می‌ماند.</p>
      <div class="buttons"><button type="button" data-axis="0">جمع هر روز</button><button type="button" data-axis="1">جمع هر نفر</button></div>
      <div class="matrix" dir="ltr"></div><output dir="ltr" aria-live="polite"></output>`;
    const values = [[10, 20, 30], [15, 5, 25]];
    function refresh(axis) {
      const byRow = axis === 1;
      const sums = byRow ? values.map(a=>a.reduce((u,v)=>u+v,0)) : values[0].map((x,i)=>x+values[1][i]);
      const content = values.map((r,n) => r.map(v=>`<span>${v}</span>`).join('')+(byRow ? `<strong>→ ${sums[n]}</strong>`:''));
      el('.matrix').style.gridTemplateColumns = `repeat(${byRow ? 4 : 3}, minmax(0,1fr))`;
      el('.matrix').innerHTML = content.join('')+(byRow?'':sums.map(x=>`<strong>↓ ${x}</strong>`).join(''));
      el('output').textContent = `X.sum(axis=${axis}) → [${sums.join(', ')}]`;
      box.querySelectorAll('[data-axis]').forEach(btn=>btn.setAttribute('aria-pressed', String(Number(btn.dataset.axis)===axis)));
    }
    box.querySelectorAll('[data-axis]').forEach(btn => btn.addEventListener('click',()=>refresh(Number(btn.dataset.axis))));
    refresh(1);
  }

  function fit() {
    box.innerHTML = `<p>عرض از مبدأ و شیب را جابه‌جا کنید. چه ترکیبی خطای مربعی را صفر می‌کند؟</p>
      <div class="line-lab"><div><label>عرض از مبدأ <b id="bias-now"></b><input dir="ltr" type="range" min="0" max="3" step="0.1" value="0.5" id="bias"></label>
      <label>شیب <b id="slope-now"></b><input dir="ltr" type="range" min="0" max="3" step="0.1" value="1" id="slope"></label>
      <output aria-live="polite"></output></div>
      <svg role="img" aria-label="چهار نقطهٔ واقعی و پیش‌بینی یک خط قابل تنظیم" viewBox="0 0 350 230">
        <path d="M35 18 V206 H330" fill="none" stroke="var(--soft)"/>
        <path d="M35 101H320 M35 161H320 M35 41H320" fill="none" stroke="var(--edge)" stroke-dasharray="5 5"/>
        <path class="estimate" fill="none" stroke="var(--warn)" stroke-width="3"/>
        ${[0,1,2,3].map(x=>`<circle cx="${35+x*95}" cy="${206-(1+2*x)*15}" r="6" fill="var(--primary)"/><text x="${35+x*95}" y="224" text-anchor="middle" fill="var(--soft)">${x}</text>`).join('')}
      </svg></div>`;
    function refresh() {
      const slope = Number(el('#slope').value);
      const bias = Number(el('#bias').value);
      const error = [0,1,2,3].reduce((s,x)=>s+(bias+slope*x-(1+2*x))**2,0)/4;
      el('#bias-now').textContent=fa(bias.toFixed(1));
      el('#slope-now').textContent=fa(slope.toFixed(1));
      el('.estimate').setAttribute('d',`M35 ${206-bias*15} L320 ${206-(bias+3*slope)*15}`);
      el('output').textContent=`میانگین مربعات خطا: ${fa(error.toFixed(3))}`;
    }
    box.querySelectorAll('input').forEach(node=>node.addEventListener('input',refresh));
    refresh();
  }

  function threshold() {
    const scores = [.95, .8, .7, .4, .78, .55, .35, .27, .2, .14];
    box.innerHTML = `<p>برای همان ۱۰ درخواست، نمره‌های فرضی تعیین کرده‌ایم. چهار مورد اول واقعاً مهم‌اند. از دست دادن هر کدام، پنج برابر یک هشدار بی‌جا هزینه دارد.</p>
      <label>Threshold <strong class="now"></strong><input dir="ltr" type="range" min="0" max="100" value="50"></label>
      <div class="threshold-grid" dir="ltr"></div><output aria-live="polite"></output><small>TP: درست پیدا شد · FN: جا ماند · FP: هشدار اضافه · TN: درست رد شد</small>`;
    function refresh() {
      const t = Number(el('input').value)/100;
      const labels = scores.map((s,i)=> i<4 ? (s>=t?'TP':'FN') : (s>=t?'FP':'TN'));
      el('.now').textContent=fa(t.toFixed(2));
      el('.threshold-grid').innerHTML = scores.map((s,i)=>`<span class="${labels[i]}">${s.toFixed(2)}<br><b>${labels[i]}</b></span>`).join('');
      const count = name => labels.filter(l=>l===name).length;
      const fp = count('FP'), fn = count('FN');
      el('output').textContent=`هشدار بی‌جا: ${fa(fp)} · جا مانده: ${fa(fn)} · هزینه: ${fa(fp+5*fn)}`;
    }
    el('input').addEventListener('input', refresh);
    refresh();
  }
})();
