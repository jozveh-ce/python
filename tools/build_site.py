"""Local-first Jozveh reader. Build with: python tools/build_site.py --out _site

The source of truth is the set of committed notebook files. This program renders
stored outputs and Markdown; it never executes any notebook or quiz module.
"""
from __future__ import annotations

import argparse
import ast
import base64
import html
import json
import math
import re
import shutil
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from markdown_it import MarkdownIt
from PIL import Image, ImageFilter
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'site'
LESSONS = ROOT / 'lessons'
COURSE = json.loads((SRC / 'course.json').read_text(encoding='utf-8'))
TRACK = COURSE['repo']
REPO = 'https://github.com/jozveh-ce/' + TRACK
URL = 'https://jozveh-ce.github.io/' + TRACK + '/'
ROADMAP = 'https://github.com/jozveh-ce/roadmap'
ZIP = 'downloads/' + TRACK + '-lessons.zip'
OFFLINE = 'downloads/' + TRACK + '-offline.zip'
OFFLINE_BUTTON = f'<a class="btn" href="{OFFLINE}" download>مطالعهٔ آفلاین ↓</a>'
PDF = 'cheatsheet/' + TRACK + '-cheatsheet-fa.pdf'
MD = MarkdownIt('commonmark', {'html': True, 'breaks': False}).enable('table').enable('strikethrough')
FA = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')
EN = str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789')
LEVELS = {'beginner': 'مقدماتی', 'intermediate': 'متوسط', 'advanced': 'پیشرفته'}
H = html.escape


def fa(value):
    return str(value).translate(FA)


def label(value):
    return fa(value).replace('.', '٫')


def plain(s):
    return html.unescape(re.sub('<[^>]*>', '', s)).strip()


def source(cell):
    return ''.join(cell['source'])


def answers(key='ANSWER_KEYS'):
    tree = ast.parse((LESSONS/'quiz.py').read_text(encoding='utf-8'))
    for entry in tree.body:
        if isinstance(entry, ast.Assign) and getattr(entry.targets[0], 'id', None) == key:
            return ast.literal_eval(entry.value)
    raise ValueError('Missing quiz keys')


def course():
    keys = answers()
    exams = answers('EXAM_KEYS')
    pages = []
    for path in sorted(LESSONS.glob('[0-9]*/*.ipynb')):
        nb = json.loads(path.read_text(encoding='utf-8'))
        meta = nb['metadata']['lesson']
        assert meta['module'] == path.parent.name and meta['track'] == TRACK
        lid = meta['id']
        pages.append(dict(nb=nb, meta=meta, path=path, id=lid, page=f'{path.parent.name}/{path.stem}.html', keys=keys[lid], exam=exams.get(meta.get('chapter_exam'),[])))
    assert len(pages) == len(set(v['id'] for v in pages)) == len(keys)
    assert sum(bool(p['exam']) for p in pages) == len(COURSE['modules'])
    return pages


def dark_map(r, g, b):
    # Map bright paper to charcoal in HSL while keeping the order of the hues.
    high, low = max(r, g, b), min(r, g, b)
    light = (high + low)/2
    sat = (high - low)/max(.001, 1 - abs(2*light - 1))
    t = .107 + .78 * (1 - light)**.94 + .086 * math.sqrt(sat) * math.sin(light * math.pi)
    s = min(t, 1-t)/max(.001, min(light, 1-light))
    return tuple(t + (x-light)*s + shift*(1-sat)*(1-t) for x, shift in zip((r,g,b),(-.022,.003,.044)))


def dark_figures(out, images):
    if not COURSE.get('paper_figures'):
        return
    lut = ImageFilter.Color3DLUT.generate(33, dark_map)
    for src in images:
        if 'banner' in src.stem:
            continue
        dst = (out / src.relative_to(LESSONS)).with_suffix('.night.webp')
        with Image.open(src) as im:
            rgba = im.convert('RGBA')
            rgba.thumbnail((2000, 2100))
            rgb = rgba.convert('RGB')
            night = rgb.filter(lut)
            # Keep large terminal panels dark, including the light text within.
            mask = rgb.convert('L').point(lambda x: 255 if x < 61 else 0)
            small = mask.resize((max(1,mask.width//10),max(1,mask.height//10)))
            mask = small.point(lambda x: 255 if x > 160 else 0).filter(ImageFilter.MedianFilter(7))
            mask = mask.resize(rgb.size).filter(ImageFilter.GaussianBlur(2))
            night.paste(rgb,mask=mask)
            night.putalpha(rgba.getchannel('A').point(lambda x: x if x > 86 else 0))
            night.save(dst,lossless=True,method=3)


def figure(match):
    img = match.group()
    found = re.search('src="([^"]+)"', img)
    if not found:
        return img
    name = found.group(1)
    lazy = '' if 'banner' in name else ' loading="lazy"'
    if name.startswith('images/') and COURSE.get('paper_figures') and name.endswith('.webp') and 'banner' not in name:
        alt_name = name[:-5]+'.night.webp'
        img = img.replace(found.group(),f'src="{alt_name}" data-night="{alt_name}" data-day="{name}"')
    return img.replace('<img ', '<img decoding="async"'+lazy+' ',1)


LOGO = '''<svg viewBox="0 0 36 36" fill="none" aria-hidden="true"><path d="M3 6q7-2 15 3 8-5 15-3v22q-8-2-15 3-7-5-15-3Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M18 9v22M8 13l5 1m-5 5 5 1m10-6 5-1m-5 7 5-1" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'''


def hero_art():
    if TRACK == 'git-github':
        shell = '''<path class="path other" d="M110 188C143 188 125 120 167 120H249C293 120 275 188 312 188"/>
        <path d="M61 188H352" class="path"/>
        <g class="dot"><circle cx="61" cy="188" r="8"/><circle cx="110" cy="188" r="8"/><circle cx="211" cy="188" r="8"/><circle cx="312" cy="188" r="10"/><circle cx="352" cy="188" r="8" class="end"/></g>
        <g fill="var(--blue)"><circle cx="167" cy="120" r="9"/><circle cx="249" cy="120" r="9"/></g>
        <text x="169" y="97" class="mono blue">feature</text><text x="299" y="224" class="mono legend">main</text>
        <text x="58" y="259" class="mono">$ git log --graph --oneline</text>'''
    else:
        shell = '''<g font-size="17" fill="var(--text)"><text x="49" y="98"><tspan class="legend">def</tspan><tspan class="blue"> learn</tspan>(x):</text><text x="84" y="129"><tspan class="legend">return</tspan> x ** 2</text><text x="49" y="172" class="mono"><tspan class="blue">&gt;&gt;&gt;</tspan> [learn(x) for x in range(5)]</text><text x="49" y="199" class="mono legend">[0, 1, 4, 9, 16]</text></g>
        <path d="M50 264H363" class="stroke"/><path class="path other" d="M61 264L134 260L205 249L276 231L347 206"/>
        <g class="dot"><circle cx="61" cy="264" r="5"/><circle cx="134" cy="260" r="5"/><circle cx="205" cy="249" r="5"/><circle cx="276" cy="231" r="5"/><circle cx="347" cy="206" r="7" class="end"/></g>'''
    return f'''<svg class="art" viewBox="0 0 420 320" aria-label="{COURSE['art']}" role="img"><rect x="13" y="19" width="394" height="282" rx="21" class="panel" stroke-width="1.6"/><path d="M13 62H407" class="stroke"/><circle cx="38" cy="41" r="4.5" fill="#f19a8d"/><circle cx="54" cy="41" r="4.5" fill="#e6bf7a"/><circle cx="70" cy="41" r="4.5" fill="#73cdb2"/><text x="375" y="46" text-anchor="end" class="mono">{H(COURSE['terminal'])}</text>{shell}</svg>'''


def shell(title, description, page, content, count, lid='', prefix=''):
    theme_script = '''try{document.documentElement.dataset.mode=JSON.parse(localStorage.getItem('jozveh.mode'))==='day'?'day':'night'}catch(e){}'''
    return f'''<!doctype html>
<html lang="fa" dir="rtl" data-mode="night">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H(title)} · جزوه</title><meta name="description" content="{H(description)}">
<meta property="og:title" content="{H(title)}"><meta property="og:description" content="{H(description)}">
<meta property="og:image" content="{URL}assets/social-preview.png"><meta property="og:url" content="{URL}{page}">
<meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{URL}{page}">
<script>{theme_script}</script><link rel="preload" as="font" type="font/woff2" href="{prefix}assets/fonts/Vazirmatn-Variable.woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/site.css"><link rel="icon" href="{prefix}assets/book.svg">
<script src="{prefix}assets/quiz.js" defer></script>
<script src="{prefix}assets/labs.js" defer></script></head>
<body data-course="{TRACK}" data-id="{lid}" data-number="{count}">
<a href="#main" class="skip">رفتن به محتوا</a>
<header class="top"><div class="bar"><a class="brand" href="{prefix}index.html">{LOGO}جزوه <small>{COURSE['short']}</small></a>
<nav class="links" aria-label="فهرست اصلی"><a href="{prefix}index.html#lessons">درس‌ها</a><a class="extra" href="{prefix}index.html#setup">راه‌اندازی</a><a class="extra" href="{prefix}{PDF}">برگهٔ مرور</a><a class="out" href="{REPO}">GitHub ↗</a><button type="button" id="mode">☀ روشن</button></nav></div><div class="stripe"></div></header>
{content}
<footer class="footer"><a href="{ROADMAP}">نقشهٔ راه مهندسی کامپیوتر</a> · <a href="{REPO}/issues">گزارش اشکال</a> · <a href="{REPO}/discussions">گفت‌وگو</a><br>جزوه · متن و تصویرهای آموزشی CC BY-SA 4.0 · کد MIT · <a href="{prefix}assets/fonts/OFL.txt">وزیرمتن</a><br>تولید با کمک هوش مصنوعی · بازبینی انسانی ثبت نشده است.</footer>
<dialog aria-label="نمای بزرگ تصویر"><header><span></span><a target="_blank" class="modal-link" rel="noopener">اندازهٔ اصلی</a><button type="button">بستن ×</button></header><img alt=""></dialog>
</body></html>'''


def practice_deck(pages):
    links = []
    extras = []
    for p in pages:
        chapter = p['meta'].get('workshop')
        if chapter:
            links.append(
                f'<a class="bench-link" data-bench-id="{H(p["id"])}" href="{p["page"]}#workshop">'
                f'<span>{fa(str(chapter["unit"]).zfill(2))}</span>'
                f'<strong>{H(chapter["title"])}</strong><small>شروع ←</small></a>'
            )
        if 'deep_lab' in p['meta']:
            extras.append(f'<a href="{p["page"]}#deep-lab">{H(p["meta"]["deep_lab"])}</a>')
    assert len(links) == len(COURSE['modules'])
    graduation = pages[-1]
    more = '<div class="bench-bonus"><strong>مطالعهٔ پیشرفته</strong>' + ''.join(extras) + '</div>' if extras else ''
    return f"""<section class="bench-deck" id="workshops" aria-labelledby="deck-title">
    <div class="bench-title"><div><div class="eyebrow">تمرین مستقل · {fa(len(links))} فصل</div>
    <h2 id="deck-title">کارگاه‌های مسیر</h2></div>
    <a class="bench-finish" href="{graduation['page']}#project-lab"><span>پروژهٔ تکمیلی</span> {H(graduation['meta']['project_lab'])} ←</a></div>
    <p>هر فصل یک مسئلهٔ تازه دارد. جواب کوتاه را امتحان کنید، روش را توضیح دهید و یک حالت مرزی را بسنجید.</p>
    <details class="bench-menu"><summary>انتخاب کارگاه <span class="bench-count" aria-live="polite"></span></summary>
    <div class="bench-grid">{''.join(links)}</div></details>{more}</section>"""


def practice_box(lesson):
    task = lesson['meta']['workshop']
    return f"""<form class="bench-form" data-answer="{H(task['answer'])}" data-hint="{H(task['hint'])}" novalidate>
    <div class="bench-title"><label for="guess">جواب مرحلهٔ ۱</label><span class="bench-steps" aria-live="polite"></span></div>
    <div class="bench-entry"><input id="guess" inputmode="numeric" autocomplete="off" dir="ltr" maxlength="20"
    aria-describedby="guess-response" placeholder="فقط عدد" required>
    <button type="submit">بررسی جواب</button></div>
    <div id="guess-response" role="status" aria-live="polite"></div>
    <div class="bench-checks"><label><input type="checkbox">روش حل را بدون نگاه به پاسخ نوشتم.</label>
    <label><input type="checkbox">چالش را با راه‌حل مقایسه کردم.</label></div>
    <div class="bench-title"><small>دو مرحلهٔ آخر خودسنجی‌اند؛ پیشرفت در همین مرورگر می‌ماند.</small>
    <button type="button" class="bench-reset">از نو</button></div></form>"""


def home(pages, image_count):
    cards = []
    for index, (module, info) in enumerate(COURSE['modules'].items(),1):
        title,color = info
        items = []
        for p in pages:
            meta = p['meta']
            if meta['module'] != module:
                continue
            keywords = [meta['title_en'], module]
            for cell in p['nb']['cells']:
                if cell['cell_type']=='markdown':
                    keywords.extend(re.findall(r'^## (.+)',source(cell),re.M))
                    keywords.extend(re.findall(r'(?<!`)`([a-zA-Z][\w.-]{1,30})`',source(cell)))
            search = H(' '.join(dict.fromkeys(keywords)))
            items.append(f'''<li data-keywords="{search}"><a data-lesson="{p['id']}" href="{p['page']}"><b>{label(p['id'])}</b><span class="name">{H(meta['title_fa'])}</span><time title="{LEVELS[meta['level']]}">{fa(meta['duration_minutes'])} دقیقه</time></a></li>''')
        assert items, module
        end = next(p for p in pages if p['meta']['module']==module and p['exam'])
        cards.append(f'''<section class="block" style="--color:{color}" id="unit-{index}"><h3><span class="num">{fa(f'{index:02}')}</span>{H(title)}</h3><ul>{''.join(items)}</ul><div class="chapter-actions"><a href="{end['page']}#chapter-exam">آزمون فصل {fa(index)} · {fa(len(end['exam']))} سناریو ←</a></div></section>''')
    questions = sum(len(p['keys']) + len(p['exam']) for p in pages)
    exercises = len(pages) + sum(source(c).count('پاسخ پیشنهادی تمرین') for p in pages for c in p['nb']['cells'])
    hours = round(sum(p['meta']['duration_minutes'] for p in pages)/60)
    counters = [(len(pages),'درس'),(questions,'پرسش'),(exercises,'تمرین'),(image_count,'تصویر'),(hours,'ساعت')]
    metrics = ''.join(f'<div><b>{fa(number)}</b>{title}</div>' for number,title in counters)
    guide_md = (ROOT/'STUDY.md').read_text(encoding='utf-8')
    guide_text = guide_md.split('## تمرین مستقل و مسیر رفع اشکال', 1)[1].strip().removesuffix('</div>')
    study_guide = MD.render(guide_text)
    setup = MD.render((SRC/'setup.md').read_text(encoding='utf-8'))
    return f'''<main id="main" class="container">
    <div class="hero"><div><div class="eyebrow">مهندسی کامپیوتر · مسیر {fa(COURSE['number'])}</div>
    <h1>{COURSE['heading']}</h1><p>{COURSE['intro']}</p>
    <div class="buttons"><a class="btn main" href="{pages[0]['page']}">شروع از صفر ←</a><a class="btn" href="{ZIP}" download>دانلود دوره ↓</a><a class="btn" href="#setup">روش اجرا</a>{OFFLINE_BUTTON}</div><div class="resume"><a id="resume" hidden></a></div></div>{hero_art()}</div>
    <div class="metrics">{metrics}</div>
    {practice_deck(pages)}
    <details class="guide" id="setup"><summary>اولین بار است؟ راه‌اندازی و روش مطالعه</summary>{setup}</details>
    <details class="study-coach" id="practice"><summary>راهنمای خودآموز · {fa(2*len(pages))} مثال حل‌شده و مسیر رفع اشکال</summary>
    <p><a href="{pages[0]['page']}#worked-lab">دو مثال درس اول ←</a></p>{study_guide}</details>
    <section id="lessons"><div class="between title-row"><div><div class="eyebrow">فهرست مسیر</div><h2>از کجا ادامه می‌دهید؟</h2></div>
    <input class="search" type="search" id="search" placeholder="{H(COURSE['search'])}" aria-label="جست‌وجوی درس"></div>
    <div class="between micro"><span id="count">فهرست همهٔ درس‌ها</span><span>پیشرفت فقط در این مرورگر ذخیره می‌شود.</span></div><span class="meter"><span style="width:0"></span></span>
    <p id="empty" hidden>درسی پیدا نشد. واژهٔ کوتاه‌تری را امتحان کنید.</p><div class="grid">{''.join(cards)}</div></section>
    <h2 id="cheatsheet">برای مرور و تمرین</h2><div class="buttons"><a class="btn" href="{PDF}">برگهٔ مرور برای چاپ · PDF</a><a class="btn" href="{ZIP}">Notebook‌ها و Fileهای لازم · ZIP</a><a class="btn" href="{REPO}">مخزن و منابع</a></div>
    <p class="micro">زمان‌ها مربوط به بخش اصلی درس‌اند؛ برای تمرین‌های تکمیلی، آزمون فصل و پروژه‌ها زمان جداگانه بگذارید. شش آزمایش تعاملی در درس‌های ۱٫۱، ۱٫۴، ۲٫۱، ۸٫۱، ۸٫۳ و ۱۰٫۳ دارید. روی سایت می‌توانید متن، کد و خروجی را بخوانید و به پرسش‌ها جواب بدهید؛ برای تغییر و اجرای کد، کل بسته را بگیرید.</p>
    </main>'''


def quiz(raw, keys, *, exam_id=None):
    title = 'پرسش‌های پایان درس' if not exam_id else 'آزمون فصل '+fa(exam_id.split('-')[-1])
    note = ('برای هر پرسش یک گزینه انتخاب کنید. بعد از بررسی، پاسخ تشریحی را باز کنید.' if not exam_id else
            'این امتیاز مستقل از سؤال‌های درس است. چهار سناریو را بدون دیدن پاسخ‌ها حل کنید. هدف: حداقل سه پاسخ درست و حل مستقل تمرین اجرایی.')
    kind = 'chapter' if exam_id else 'lesson'
    group = 'exam-q' if exam_id else 'q'
    scope = exam_id or ''
    chunks = re.split(r'(?m)^\*\*[۱-۹]\.[ \t]+',raw)[1:]
    assert len(chunks) == len(keys), (len(chunks),len(keys))
    fields = []
    for n,chunk in enumerate(chunks,1):
        question = chunk.split('**\n',1)[0].strip()
        choices = re.findall(r'(?m)^- [۱۲۳۴]\) (.*)',chunk)
        assert len(choices) == 4, choices
        rows = ''.join(f'<label><input type="radio" name="{group}{n}" value="{i}"><span>{fa(i)}) {MD.renderInline(value)}</span></label>' for i,value in enumerate(choices,1))
        fields.append(f'<fieldset><legend>{fa(n)}. {MD.renderInline(question)}</legend>{rows}<div class="result" aria-live="polite"></div></fieldset>')
    return f'''<h2>{title}</h2><p class="assessment-note">{note}</p>
    <div class="quiz" data-id="{scope}" data-kind="{kind}" data-keys='{json.dumps(keys)}'>{''.join(fields)}<div class="question-foot"><button type="button" class="btn main grade">بررسی پاسخ‌ها</button><button class="reset" type="button">تلاش دوباره</button><span class="score" role="status"></span></div>
    <noscript>پاسخ‌های تشریحی را پایین صفحه بخوانید.</noscript></div>'''


def block(cell, page_id, index, out):
    code = source(cell).strip('\n')
    if 'web-omit' in cell.get('metadata',{}).get('tags',[]) or code.startswith(('# به‌جای None','check_answers(', '# پاسخ تمرین‌ها را اینجا بنویسید')):
        return ''
    formatted = highlight(code, PythonLexer(stripnl=False),HtmlFormatter(nowrap=True)).rstrip('\n')
    n = cell.get('execution_count') or index
    chunks = [f'<div class="codebox"><div class="between"><span class="labels">PYTHON &nbsp; / &nbsp; {n:02}</span><button type="button" class="copy">کپی کد</button></div><pre class="h"><code>{formatted}</code></pre></div>']
    for num,obj in enumerate(cell.get('outputs',[])):
        if obj['output_type']=='error':
            raise ValueError(f'Notebook error {page_id} / {n}')
        data = obj.get('data',{})
        if 'image/png' in data:
            fn = f'plot-{page_id}-{index}-{num}.png'
            (out/fn).write_bytes(base64.b64decode(''.join(data['image/png'])))
            caption = cell.get('metadata',{}).get('alt','نمودار خروجی همین مثال')
            chunks.append(f'<div class="output"><figure><img loading="lazy" src="{fn}" alt="{H(caption)}"></figure></div>')
        else:
            text = ''.join(obj.get('text',data.get('text/plain',''))).rstrip()
            if text:
                chunks.append(f'<div class="output"><div class="between"><span class="labels">OUTPUT</span></div><pre dir="ltr">{H(text)}</pre></div>')
    return ''.join(chunks)


def compact_facts(match):
    table = match.group()
    labels = re.findall(r'<th(?: [^>]*)?>(.*?)</th>', table, re.S)
    values = re.findall(r'<td(?: [^>]*)?>(.*?)</td>', table, re.S)
    if len(labels) != 5 or len(values) != 5 or 'پیش‌نیاز' not in labels[-1]:
        return table
    items = ''.join(f'<div><dt>{key}</dt><dd>{value}</dd></div>' for key, value in zip(labels, values))
    return f'<dl class="lesson-facts">{items}</dl>'


def reader(pages,index,folder):
    lesson = pages[index]
    lid = lesson['id']
    headings,parts = [], []
    if lesson['meta'].get('workshop'):
        practice_link = '<a class="pill to-field" href="#workshop">کارگاه فصل</a>'
    else:
        practice_link = '<a class="pill" href="../index.html#workshops">کارگاه‌ها</a>'
    if lesson['meta'].get('project_lab'):
        practice_link += '<a class="pill" href="#project-lab">پروژهٔ تکمیلی</a>'
    if lesson['meta'].get('deep_lab'):
        practice_link += '<a class="pill" href="#deep-lab">بررسی پیشرفته</a>'
    def heading(match):
        text = match.group(1)
        anchor = 'worked-lab' if 'مثال‌های حل‌شده' in text else ('chapter-exam' if text.startswith('آزمون فصل ') else f's{len(headings)+1}')
        if 'کارگاه فصل ·' in text:
            anchor = 'workshop'
        elif 'پروژهٔ تکمیلی ·' in text:
            anchor = 'project-lab'
        elif 'بررسی پیشرفته ·' in text:
            anchor = 'deep-lab'
        desc = re.sub(r'^[^\w\u0600-\u06ff]*','',plain(text))
        headings.append(f'<a href="#{anchor}">{H(desc)}</a>')
        return f'<h2 id="{anchor}">{text}</h2>'
    for pos,c in enumerate(lesson['nb']['cells']):
        s = source(c)
        tags = c.get('metadata', {}).get('tags', [])
        if c['cell_type']=='code':
            rendered = block(c, lid, pos, folder)
            if 'worked-example' in tags:
                markup, marker, transcript = rendered.partition('<div class="output">')
                if not marker:
                    raise ValueError(f'Missing worked output in {lid}: {pos}')
                rendered = (markup + '<details class="worked-result"><summary>نمایش خروجی و دلیل آن</summary>'
                            + marker + transcript)
            if 'challenge-example' in tags:
                rendered = ('<details class="lab-reference"><summary>نمایش کد مرجع، Testها و خروجی اجرا</summary>'
                            + rendered + '</details>')
            parts.append(rendered)
            continue
        if '## ✅ پرسش‌های پایان درس' in s:
            content = quiz(s,lesson['keys'])
        elif '## 🎓 آزمون فصل ' in s:
            content = quiz(s,lesson['exam'],exam_id=lesson['meta']['chapter_exam'])
        else:
            s = '\n'.join(row for row in s.split('\n') if '🏠 فهرست مسیر' not in row)
            s = s.replace(URL+'#setup', '../index.html#setup')
            s = s.replace(REPO+'/tree/main/cheatsheet','../index.html#cheatsheet')
            s = re.sub(re.escape(REPO)+r'/blob/main/lessons/([\w-]+)/([\w-]+)\.ipynb',r'../\1/\2.html',s)
            content = re.sub(r'<img\b[^>]+>',figure,MD.render(s))
        if '<h1>' in content and '<table>' in content:
            content = re.sub(r'<table>.*?</table>', compact_facts, content, count=1, flags=re.S)
        content = re.sub(r'<h2>(.*?)</h2>',heading,content)
        if 'worked-question' in tags:
            parts.append('<section class="example-card">')
        css = 'md lab-lead' if 'worked-intro' in tags else 'md'
        if 'field-work' in tags:
            assert '<details>' in content, lid
            content = content.replace('<details>', practice_box(lesson) + '<details>', 1)
            css += ' field-work'
        elif 'lab-task' in tags:
            css += ' lab-task'
        elif '**پرسش ۱: گزینه' in s:
            css += ' lesson-explanations'
        elif '**سناریوی ۱: گزینه' in s:
            css += ' exam-explanations'
        parts.append(f'<section class="{css}">{content}</section>')
        if 'worked-answer' in tags:
            parts.append('</details></section>')
    body='\n'.join(parts)
    assert body.count('class="worked-result"') == 2 and body.count('id="worked-lab"') == 1, lid
    assert body.count('class="quiz"') == 1+bool(lesson['exam']) and 'جمع‌بندی' in body and 'پاسخ پیشنهادی تمرین ۳' in body
    def direction(delta):
        idx = index+delta
        txt = 'درس پیش' if delta<0 else 'درس بعد'
        if 0<=idx<len(pages):
            p = pages[idx]
            return f'''<a href="../{p['page']}"><span>{txt} · {label(p['id'])}</span>{H(p['meta']['title_fa'])}</a>'''
        return '<a href="../index.html#lessons"><span>فهرست</span>همهٔ درس‌ها</a>'
    name = lesson['path'].name
    return f'''<main id="main" class="container layout"><div class="reader">
    <div class="between micro"><a href="../index.html#lessons">فهرست درس‌ها</a><span>درس {fa(index+1)} از {fa(len(pages))}</span></div>
    <span class="meter"><span style="width:{100*(index+1)/len(pages):.2f}%"></span></span>
    <div class="stack">{practice_link}<a class="pill to-lab" href="#worked-lab">مثال‌های حل‌شده</a><a class="pill" href="../{ZIP}" download>بستهٔ کامل برای اجرا ↓</a><a class="pill" href="{name}" download>فقط Notebook</a><a class="pill" href="../index.html#setup">روش اجرا</a><a class="pill" href="{REPO}/blob/main/lessons/{lesson['meta']['module']}/{name}">GitHub ↗</a></div>
    <article>{body}</article><button class="finish" type="button" aria-pressed="false">خواندن این درس را تمام کردم</button>
    <nav class="nav" aria-label="جابه‌جایی بین درس‌ها">{direction(-1)}{direction(1)}</nav></div>
    <aside class="rail" aria-label="فهرست این درس"><h3>در این درس</h3>{''.join(headings)}<hr><a href="../index.html#lessons">همهٔ درس‌ها</a><a href="../{PDF}">برگهٔ مرور ↓</a></aside></main>'''


def make_zip(dst,pages,images):
    dst.parent.mkdir(parents=True,exist_ok=True)
    paths = [p['path'] for p in pages] + images
    paths += [ROOT/name for name in ('README.md','LICENSE','LICENSE-CODE','requirements.txt','assets/track-banner.webp',PDF)]
    paths += [p for p in (ROOT/'lessons').glob('*.py') if p.name in ('quiz.py','playground.py','coach.py','studio.py','shell_lab.py')]
    for extra in COURSE.get('bundle',[]):
        paths.append(ROOT/extra)
    with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED) as archive:
        for p in paths:
            if p.is_symlink() or not p.resolve().is_relative_to(ROOT):
                raise ValueError('Unexpected bundle path')
            archive.write(p,f'{TRACK}/{p.relative_to(ROOT).as_posix()}')




def offline_edition(out):
    """Keep a local reader, including the notebook bundle, usable after extraction."""
    target = out / OFFLINE
    files = sorted(p for p in out.rglob('*') if p.is_file() and p != target)
    with zipfile.ZipFile(target, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            if path.is_symlink() or not path.resolve().is_relative_to(out):
                raise ValueError('Unexpected site path')
            if path.name.startswith('.') or path.name in ('404.html', 'sitemap.xml'):
                continue
            entry = f'{TRACK}-offline/{path.relative_to(out).as_posix()}'
            if path.name == 'index.html':
                page = path.read_text(encoding='utf-8')
                page = page.replace(OFFLINE_BUTTON, '<span class="micro">نسخهٔ آفلاین · منابع بیرونی و GitHub به اینترنت نیاز دارند.</span>')
                archive.writestr(entry, page.encode('utf-8'))
            else:
                archive.write(path, entry)


def build(out):
    if out.exists() and any(out.iterdir()):
        if not (out/'.jozveh-build').is_file() or (out/'.jozveh-build').read_text() != TRACK:
            raise FileExistsError('Choose an empty output folder.')
        shutil.rmtree(out)
    out.mkdir(parents=True,exist_ok=True)
    (out/'.jozveh-build').write_text(TRACK)
    assets = out/'assets'
    assets.mkdir(exist_ok=True)
    for name in ('site.css','quiz.js','labs.js'):
        shutil.copy(SRC/name,assets/name)
    shutil.copytree(SRC/'fonts', assets/'fonts')
    (assets/'book.svg').write_text(LOGO.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').replace('currentColor','#66c7ae'),encoding='utf-8')
    for name in ('track-banner.webp','social-preview.png'):
        shutil.copy(ROOT/'assets'/name,assets/name)
    (out/'cheatsheet').mkdir()
    shutil.copy(ROOT/PDF,out/PDF)
    pages = course()
    images = []
    for module in COURSE['modules']:
        dest = out / module / 'images'
        dest.mkdir(parents=True,exist_ok=True)
        for p in sorted((LESSONS/module/'images').glob('*.webp')):
            images.append(p)
            shutil.copy(p,dest/p.name)
    dark_figures(out, images)
    for i,p in enumerate(pages):
        target=out/p['page']
        article=reader(pages,i,target.parent)
        title=f"درس {label(p['id'])}: {p['meta']['title_fa']}"
        content=shell(title, title+' · '+COURSE['title'],p['page'],article,len(pages),p['id'],'../')
        target.write_text(content,encoding='utf-8')
        shutil.copy(p['path'],target.parent/p['path'].name)
    (out/'index.html').write_text(shell(COURSE['title'],COURSE['intro'],'',home(pages,len(images)),len(pages)),encoding='utf-8')
    back=f'<main class="container" id="main"><h1>این نشانی پیدا نشد</h1><a href="/{TRACK}/">برگشت به فهرست درس‌ها</a></main>'
    (out/'404.html').write_text(shell('صفحه پیدا نشد','','404.html',back,len(pages),prefix='/'+TRACK+'/'),encoding='utf-8')
    urls = [URL]+[URL+p['page'] for p in pages]
    locs = ''.join('<url><loc>'+escape(url)+'</loc></url>' for url in urls)
    (out/'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{locs}</urlset>',encoding='utf-8')
    (out/'.nojekyll').touch()
    make_zip(out/ZIP,pages,images)
    offline_edition(out)
    print(f'{TRACK}: {len(pages)} lessons and {len(images)} graphics; chapter and lesson tests ready')


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--out',default='_site')
    build(Path(cli.parse_args().out).resolve())
