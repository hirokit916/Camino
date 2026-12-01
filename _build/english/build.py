# -*- coding: utf-8 -*-
"""Camino English (caminotutor.com/english/) — page generator.

Writes english/**/index.html from the content in this file. The header tabs,
footer, head tags and structured data come from page(). Styles live in
english/assets/style.css, scripts in english/assets/site.js, and the icons
are drawn by _build/english/icons.py.

Run from the repository root:
    python3 _build/english/icons.py     (only when an icon changes)
    python3 _build/english/build.py

Writing rules applied to every page:
  - '|' inside text marks where a heading may wrap; it becomes <wbr>
  - no 。 at the end of a paragraph, list item or heading (only between sentences)
  - never link to the tutoring site; every link stays under /english/

Photos: english/assets/img/hero.jpg is the large photo at the top of the home
page. While it is the same file as tutor.jpg (the portrait), the home page shows
the tutor section without a second copy of the portrait.
"""
import html as H
import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'english')
IMG = os.path.join(OUT, 'assets', 'img')
SITE = 'https://caminotutor.com'
BASE = '/english/'
LASTMOD = '2026-12-01'
ASSET_V = '20261129'

TABS = [('features/', '指導の特長'), ('lessons/', 'レッスン内容'), ('tutor/', '講師紹介'),
        ('price/', '料金'), ('faq/', 'よくある質問')]
LEGAL = [('company/', '運営者情報'), ('terms/', '利用規約'), ('privacy/', 'プライバシーポリシー'),
         ('tokushoho/', '特定商取引法に基づく表記')]
FONTS = ('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+JP:wght@400;500;600'
         '&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,700;1,6..72,400&display=swap')
MAIL = 'hirokit916@gmail.com'
NAME = '髙島 宏樹'

# ------------------------------------------------------------------ assets
os.makedirs(IMG, exist_ok=True)
for src, dst in [('logo-mark.png', 'mark.png'), ('logo-mckinsey.png', 'logo-mckinsey.png'),
                 ('logo-rolandberger.png', 'logo-rolandberger.png'), ('logo-pwc.png', 'logo-pwc.png'),
                 ('tutor.jpg', 'tutor.jpg'), ('favicon-32.png', 'icon-32.png'),
                 ('apple-touch-icon.png', 'apple-touch-icon.png')]:
    d = os.path.join(IMG, dst)
    if not os.path.exists(d):
        shutil.copyfile(os.path.join(ROOT, src), d)


# ------------------------------------------------------------------ helpers
def u(path=''):
    return BASE + path


def ic(name, size=64, cls=''):
    # the pages no longer show icons; kept so the content tables stay unchanged
    return ''


FINAL = re.compile(r'。(?=\s*(?:</(?:p|li|h[1-6]|dd|dt|figcaption|summary|blockquote)>|<br))')


def clean(s):
    return FINAL.sub('', s.replace('|', '<wbr>'))


def text(s):
    """plain text for meta tags and structured data"""
    return H.unescape(re.sub(r'<[^>]+>', '', s.replace('|', ''))).strip()


# small line icons (24px grid) for the worries list
LINE = {
    'talk': '<path d="M3.5 5.5h11a2 2 0 0 1 2 2v5.5a2 2 0 0 1-2 2H9l-3.5 3v-3h-2a2 2 0 0 1-2-2V7.5a2 2 0 0 1 2-2z"/><path d="M16.5 9.5h2a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-1v2.5l-3.2-2.5H12"/>',
    'alert': '<path d="M4 4.5h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-8l-5 3.5v-3.5H4a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2z"/><path d="M12 8v4"/><path d="M12 14.6h.01"/>',
    'doc': '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M10 12.2a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9v.5"/><path d="M12 18h.01"/>',
    'wave': '<path d="M3 12h1.5M7 8.5v7M10.5 5v14M14 8v8M17.5 10v4M21 12h-1"/>',
    'cup': '<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 10.5h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 3.5c-.8 1 .8 2 0 3M12 3.5c-.8 1 .8 2 0 3"/>',
}


def line(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{LINE[name]}</svg>')


CAL = ('<svg class="dp-ic" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" '
       'stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/>'
       '<path d="M3 10h18M8 3v4M16 3v4"/></svg>')

ORG = {'@type': 'EducationalOrganization', '@id': SITE + BASE + '#org', 'name': 'Camino English',
       'url': SITE + BASE, 'logo': SITE + u('assets/img/mark.png'), 'email': MAIL,
       'founder': {'@type': 'Person', 'name': NAME}}


def page(path, title, desc, body, active=None, crumb=None, js=False, ld=None):
    """path: '' for the home page, 'features/' etc. crumb: label shown after the home crumb."""
    tabs = ''.join(f'<a href="{u(h)}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in TABS)
    ftabs = ''.join(f'<a href="{u(h)}">{t}</a>' for h, t in TABS)
    flegal = ''.join(f'<a href="{u(h)}">{t}</a>' for h, t in LEGAL)
    url = SITE + u(path)
    desc = text(desc).rstrip('。')
    graph = [ld] if isinstance(ld, dict) else list(ld or [])
    if crumb:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Camino English', 'item': SITE + BASE},
            {'@type': 'ListItem', 'position': 2, 'name': crumb, 'item': url}]})
    ldj = ''
    if graph:
        ldj = ('<script type="application/ld+json">' +
               json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False) + '</script>\n')
    bc = ''
    if crumb:
        bc = f'<nav class="crumb" aria-label="パンくずリスト"><a href="{u()}">Camino English</a><span>{crumb}</span></nav>'
    body = clean(body.replace('{CRUMB}', bc))
    clip = ''
    doc = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(text(title))}</title>
<meta name="description" content="{H.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#fdfcfa">
<link rel="icon" href="{u('assets/img/icon-32.png')}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{u('assets/img/apple-touch-icon.png')}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Camino English">
<meta property="og:title" content="{H.escape(text(title))}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{u('assets/img/og.jpg')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{u('assets/style.css')}?v={ASSET_V}">
{ldj}</head>
<body>
{clip}<a class="skip" href="#main">本文へ移動</a>
<header class="top"><div class="wrap">
 <a class="brand" href="{u()}" aria-label="Camino English ホーム"><img src="{u('assets/img/mark.png')}" alt="" width="44" height="44"><span class="bt"><b>CAMINO</b><small>English</small></span></a>
 <nav class="nav" id="nav" aria-label="メニュー">{tabs}<a class="btn btn-solid nav-cta" href="{u('contact/')}">無料カウンセリングに申し込む</a></nav>
 <a class="btn btn-solid sm hd-cta" href="{u('contact/')}">無料カウンセリング</a>
 <button class="menu" type="button" aria-label="メニューを開く" aria-expanded="false" aria-controls="nav"><span></span></button>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
 <div>
  <a class="brand" href="{u()}" aria-label="Camino English ホーム"><img src="{u('assets/img/mark.png')}" alt="" width="40" height="40" loading="lazy"><span class="bt"><b>CAMINO</b><small>English</small></span></a>
  <p class="ft-tag">オンライン・マンツーマン英会話<br>レッスン時間　平日 9:00〜17:00</p>
 </div>
 <div class="ft-nav">
  <nav aria-label="フッターメニュー">{ftabs}<a href="{u('contact/')}">無料カウンセリング</a></nav>
  <nav class="legal-links" aria-label="運営者情報と規約">{flegal}</nav>
 </div>
 <p class="copy">© 2026 Camino English</p>
</div></footer>
<script src="{u('assets/site.js')}?v={ASSET_V}" defer></script>
</body>
</html>
'''
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(doc)


def phead(h1, lead='', label='', leaf=True):
    ld = f'<p class="lead">{lead}</p>' if lead else ''
    lf = f'<img class="ph-leaf" src="{u("assets/img/leaf-a.jpg")}" alt="" width="344" height="288">' if leaf else ''
    return f'<section class="phead">{lf}<div class="wrap">{{CRUMB}}<h1>{h1}</h1>{ld}</div></section>'


SILK = '<div class="silk" aria-hidden="true"></div>'


def closing():
    return f'''<section class="closing">{SILK}
 <img class="cl-ph" src="{u('assets/img/desk.jpg')}" alt="" width="685" height="272" loading="lazy">
 <div class="wrap"><div class="in">
  <h2>無料カウンセリング</h2>
  <p>現在の英語力、学習目的、英語を使用する場面などをお伺いします。30分のオンライン相談を通じて、レッスン内容や受講方法をご案内します</p>
  <a class="btn" href="{u('contact/')}">無料カウンセリングに申し込む</a>
 </div></div>
</section>'''


# ------------------------------------------------------------------ shared content
PLANS = [
    # key, name, pace, amount, per, unit line, who it suits, recommended
    ('single', '単発レッスン', '1回ずつ受講', '6,000', '回', '1回 50分', '面接の前など、必要なときに1回ずつ受講したい方に', False),
    ('m4', '月4回プラン', '週1回のペース', '22,000', '月', '1回あたり 5,500円', '無理なく続けながら、使える表現を定着させたい方に', True),
    ('m8', '月8回プラン', '週2回のペース', '40,000', '月', '1回あたり 5,000円', '面接や赴任の準備など、短期間で集中して練習したい方に', False),
]


def plan_table(action=True):
    rows = ''
    for key, name, pace, amt, per, unit, who, rec in PLANS:
        each = amt if key == 'single' else unit.replace('1回あたり ', '').replace('円', '')
        go = f'<td class="go"><a href="{u('contact/')}?plan={key}">このプランで相談する</a></td>' if action else ''
        rows += (f'<tr><th scope="row">{name}<span>{pace}</span></th>'
                 f'<td class="amt">{amt}<small>円 / {per}</small></td><td class="each">{each}<small>円</small></td>{go}</tr>')
    head = '<th></th>' if action else ''
    return (f'<div class="ptab-wrap"><table class="ptab"><thead><tr><th scope="col">プラン</th><th scope="col">料金（税込）</th>'
            f'<th scope="col">1回あたり</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>')


FEATS = [
    # id, title, one line for the home page, paragraphs for the features page, visual
    ('natural', '英語の自然さを|判断する',
     '文法的な正しさだけでなく、語彙の選択、表現の強さ、丁寧さ、会話における適切さを扱います',
     ['文法的な正しさだけでなく、語彙の選択、表現の強さ、丁寧さ、会話における適切さを扱います。',
      '同じ依頼でも、Can you…? と Could you…? では受け取られ方が変わります。英語を母語とする立場から、場面に対して表現が強すぎないか、硬すぎないかを判断し、言い換えを示します'],
     'asks'),
    ('difference', '日本語との違いを|説明する',
     '日本語の表現を英語に置き換える際に生じる意味やニュアンスの違いを、日本語で具体的に解説します',
     ['日本語の表現を英語に置き換える際に生じる意味やニュアンスの違いを、日本語で具体的に解説します。',
      '「よろしくお願いします」「お疲れさまです」のように、英語に決まった対応表現がない言葉もあります。場面ごとにどの言い方を選ぶかを、理由とあわせて説明します'],
     'pair'),
    ('pron', '発音と|コミュニケーションを扱う',
     '個々の音だけでなく、ストレス、イントネーション、会話の進め方や文化的な背景も指導します',
     ['個々の音だけでなく、ストレス、イントネーション、会話の進め方や文化的な背景も指導します。',
      'LとR、thなどの音は、日本語の音との違いから原因を説明し、その場で聞き取って修正します。あいづち、話題の切り出し方、断り方など、会話の慣習の違いも扱います'],
     'stress'),
    ('business', 'ビジネスの現場を|踏まえて指導する',
     'グローバルコンサルティングファームでの勤務経験をもとに、会議、プレゼンテーション、面接など、実務で必要となる英語を扱います',
     ['グローバルコンサルティングファームでの勤務経験をもとに、会議、プレゼンテーション、面接など、実務で必要となる英語を扱います。',
      '結論を先に述べる、根拠を示す、相手の発言を確認する。英語での業務上のやりとりを、受講者の業務内容に合わせて練習します'],
     'seq'),
    ('feedback', '振り返りと|言い換えを行う', '',
     ['レッスン中の発話を振り返り、より適切な表現を確認します。',
      '解説にとどめず、確認した表現を使ってもう一度話すところまで行います'],
     'loop'),
    ('tutor', '毎回同じ講師が|担当する', '',
     ['すべてのレッスンを講師本人が担当します。',
      '目標やこれまでに扱った表現、課題を把握したうえで、前回の内容から継続して指導します'],
     'tick'),
]

THEMES = [
    # id, English name, what it covers, how it is taught
    ('business', 'Business English', '会議、プレゼンテーション、海外メンバーとの協業、意見交換、交渉、業務上のコミュニケーション',
     '担当している業務や実際の会議の内容をもとに、ロールプレイで練習します'),
    ('everyday', 'Everyday English', '日常会話、旅行、海外生活、自己紹介、社交の場での会話',
     '近況や関心のある話題を通じて、会話の幅を広げます'),
    ('pronunciation', 'Pronunciation &amp; Expression', '発音、イントネーション、語彙の選択、表現のニュアンス、英語特有のリズム',
     '実際に話す内容を素材に、音と表現の両面から確認します'),
    ('interview', 'Interview &amp; Speaking Test Preparation', '英語面接、職務経歴の説明、質問への回答、TOEFL・IELTS・英検のスピーキング',
     '想定される質問への回答を、内容と構成の両面から準備します。試験対策の範囲は、無料カウンセリングでご相談ください'),
]

STRESS = [
    ('<b>r</b>ight<i>/</i>|<b>l</b>ight<i>/</i>|<b>th</b>ink<i>/</i>|<b>s</b>ink', '日本語にない音の違いで、別の単語になる'),
    ('<b>PHO</b>tograph<i>/</i>|pho<b>TO</b>graphy<i>/</i>|photo<b>GRAPH</b>ic', '同じ語の仲間でも、強く読む位置が変わる'),
    ('<b>RE</b>cord<small>（名詞）</small><i>/</i>|re<b>CORD</b><small>（動詞）</small>', '品詞によって、アクセントの位置が変わる'),
    ('I didn’t say <b>HE</b> took it.<i>/</i>|I didn’t <b>SAY</b> he took it.', 'どの言葉を強調するかで、伝わる意味が変わる'),
]


def stress_list():
    return '<ul class="stress">' + ''.join(
        f'<li><p class="w" lang="en">{w}</p><p class="j">{j}</p></li>' for w, j in STRESS) + '</ul>'


FIRMS = (f'<img src="{u("assets/img/logo-mckinsey.png")}" alt="McKinsey &amp; Company" width="512" height="160">'
         f'<img src="{u("assets/img/logo-rolandberger.png")}" alt="Roland Berger" width="332" height="160">'
         f'<img class="pwc" src="{u("assets/img/logo-pwc.png")}" alt="PwC" width="211" height="160">')

FACTS = f'''<dl class="facts">
 <div><dt>職務経歴</dt><dd class="lg">{FIRMS}</dd></div>
 <div><dt>学歴</dt><dd class="ka">Canadian Academy・|国際バカロレア（IB）取得<br>早稲田大学 卒業<br>University College London（UCL）|修士課程修了</dd></div>
 <div><dt>資格</dt><dd>米国教員資格</dd></div>
 <div><dt>指導経験</dt><dd>約10年</dd></div>
 <div><dt>使用言語</dt><dd>英語・日本語（ともに母語）</dd></div>
</dl>
<p class="note facts-note">※記載の企業名は、講師個人の職務経歴を示すものです</p>'''

# ------------------------------------------------------------------ home
pil = ''.join(f'<li><h3>{t}</h3><p>{h}</p></li>' for k, t, h, _, _ in FEATS if h)
svc = ''.join(f'<li><a href="{u("lessons/")}#{k}"><span class="en" lang="en">{e}</span><span class="ja">{w}</span></a></li>' for k, e, w, _ in THEMES)

home = f'''<section class="hero">
 <img class="hero-ph" src="{u('assets/img/hero.jpg')}" alt="オンラインで英語レッスンを受ける様子" width="1648" height="928" fetchpriority="high">
 <div class="wrap">
 <div class="hero-copy">
  <h1 class="h1-short">オンライン英会話</h1>
  <p class="lead">社会人のためのマンツーマンレッスン。ビジネス英語から日常会話まで、表現のニュアンスや発音も日本語で説明します</p>
  <p class="hero-meta"><span>平日 9:00〜17:00（日本時間）</span><i aria-hidden="true">｜</i><span>1回50分 6,000円（税込）</span></p>
  <div class="cta"><a class="btn" href="{u('contact/')}">無料カウンセリングに申し込む</a><a class="tlink" href="{u('price/')}">料金を見る</a></div>
 </div>
 <figure class="sample">
  <p class="sample-ja">よろしくお願いします</p>
  <p class="sample-en" lang="en">Great to meet you. I’m looking forward to working with you.</p>
  <p class="sample-en" lang="en">I’d really appreciate your help with this.</p>
  <figcaption>英語に決まった対応表現がない日本語は、場面に応じて言い方を選びます</figcaption>
 </figure>
 </div>
 {SILK}
</section>

<section class="sec"><div class="wrap">
 <div class="head2">
  <h2>指導の特長</h2>
  <p>英語と日本語、両方を母語とする講師による英語指導</p>
 </div>
 <ul class="pillars">{pil}</ul>
 <p class="sec-link"><a class="tlink" href="{u('features/')}">指導の特長を詳しく見る</a></p>
</div></section>

<section class="sec"><div class="wrap">
 <div class="head2">
  <h2>レッスン内容</h2>
  <p>目的・使用場面に応じたレッスン。複数の内容を組み合わせることもできます。どの内容も同じ料金です</p>
 </div>
 <ul class="svc">{svc}</ul>
</div></section>

<section class="sec has-leaf"><img class="sec-leaf" src="{u('assets/img/leaf-b.jpg')}" alt="" width="528" height="336" loading="lazy"><div class="wrap tb">
 <img class="tb-ph" src="{u('assets/img/tutor.jpg')}" alt="講師 髙島宏樹" width="1254" height="1254" loading="lazy">
 <div>
  <h2 class="tb-name">{NAME}<span lang="en">Hiroki Takashima</span></h2>
  <p class="bio">神戸のインターナショナルスクールで学び、国際バカロレア（IB）を取得。早稲田大学を卒業後、University College London（UCL）で修士号を取得。グローバルコンサルティングファーム（PwC、Roland Berger、McKinsey）に勤務し、英語での会議、プレゼンテーション、海外拠点との協業を経験。約10年間の家庭教師経験もあり、英語を母語とする立場と、日本語話者に指導する立場の双方からレッスンを行っています</p>
  <div class="firms" aria-label="講師の職務経歴">{FIRMS}</div>
  <p class="sec-link"><a class="tlink" href="{u('tutor/')}">講師紹介を見る</a></p>
 </div>
</div></section>

<section class="sec"><div class="wrap">
 <div class="head2">
  <h2>料金</h2>
  <p>入会金・教材費なし。契約期間の定めなし。レッスンは平日9:00〜17:00（日本時間）、Zoom または Google Meet で行います</p>
 </div>
 {plan_table(False)}
 <p class="sec-link"><a class="tlink" href="{u('price/')}">料金とお支払いの詳細</a></p>
</div></section>

{closing()}'''

page('', 'Camino English｜社会人のためのオンライン英会話（マンツーマン）',
     '社会人のためのマンツーマンのオンライン英会話。英語と日本語、両方を母語とする講師が指導します。ビジネス英語から日常会話まで、表現のニュアンスや発音、英語圏のコミュニケーションの慣習も日本語で説明します。オンライン、平日9:00〜17:00、1回50分・6,000円（税込）',
     home, ld=[{'@type': 'WebSite', '@id': SITE + BASE + '#website', 'url': SITE + BASE, 'name': 'Camino English', 'inLanguage': 'ja'},
               dict(ORG, description='英語と日本語を母語とする講師によるオンライン・マンツーマン英語レッスン（平日 9:00〜17:00）'),
               {'@type': 'Service', 'name': 'オンライン・マンツーマン英語レッスン', 'provider': {'@id': SITE + BASE + '#org'},
                'offers': [{'@type': 'Offer', 'name': n, 'price': a.replace(',', ''), 'priceCurrency': 'JPY'} for _, n, _, a, _, _, _, _ in PLANS]}])

# ------------------------------------------------------------------ features
VIS = {
    'pair': ('<div class="sample"><p class="sample-ja">よろしくお願いします</p>'
             '<p class="sample-en" lang="en">Great to meet you. I’m looking forward to working with you.</p>'
             '<p class="sample-en" lang="en">I’d really appreciate your help with this.</p>'
             '<p class="sample-c">初対面のあいさつと、仕事を依頼する場面での言い方の例</p></div>'),
    'seq': '<ol class="seq v"><li>結論を先に述べる</li><li>根拠を示す</li><li>相手の発言を確認する</li></ol>',
    'asks': '<div class="asks"><p>この言い方は、相手に強く聞こえないか</p><p>依頼を断るとき、どこまで直接言うか</p></div>',
    'loop': '<ol class="seq"><li>話す</li><li>振り返る</li><li>言い換えて話す</li></ol>',
    'stress': stress_list(),
    'tick': '<ul class="tick"><li>前回扱った内容から継続して指導</li><li>課題となっている表現を踏まえて練習</li><li>目標の変化に合わせて内容を調整</li></ul>',
}
fx = ''.join(f'<li id="{k}"><div><h2>{t}</h2>{"".join(f"<p>{p}</p>" for p in ps)}</div><div class="fx-v">{VIS[v]}</div></li>'
             for k, t, _, ps, v in FEATS)
feat = f'''{phead('指導の特長', '英語と日本語、両方を母語とする講師による英語指導')}
<section class="sec tight"><div class="wrap">
 <ul class="fx">{fx}</ul>
</div></section>
{closing()}'''
page('features/', '指導の特長｜Camino English', '英語の自然さの判断、日本語との違いの説明、発音とコミュニケーション、ビジネスの現場を踏まえた指導。英語と日本語、双方の言語感覚を活かしたマンツーマンレッスン', feat,
     'features/', '指導の特長')

# ------------------------------------------------------------------ lessons
th = ''.join(f'<article class="th" id="{k}"><h2 lang="en">{e}</h2><p class="what">{a}</p><p>{b}</p></article>'
             for k, e, a, b in THEMES)
steps = [('ウォームアップ', '10分', ['最近の出来事や身近な話題について、英語で会話します。', '雑談を通じて、英語を話す準備を整えます']),
         ('ロールプレイ', '20分', ['会議、面接、会食、旅行など、その日のテーマに沿って練習します。', '講師が相手役となり、質問や追加の問いかけを交えながら、実際の場面に近いやりとりを行います']),
         ('フィードバック・|言い換え練習', '15分', ['伝わりにくかった部分や、より適切な表現を振り返ります。', '必要に応じて日本語で解説し、学んだ表現を使ってもう一度話します']),
         ('振り返り', '5分', ['その日に学んだポイントを整理し、次の会話で使いたい表現を確認します'])]
st = ''.join(f'<li><span class="n">{k}</span><h3>{t}</h3><span class="min">{m}</span><p>{"".join(ps)}</p></li>'
             for k, (t, m, ps) in enumerate(steps, 1))
less = f'''{phead('レッスン内容', '目的・使用場面に応じたレッスン。複数の内容を組み合わせることもできます。どの内容も同じ料金です')}
<section class="sec tight"><div class="wrap">
 <div class="themes">{th}</div>
</div></section>
<div class="shelf" aria-hidden="true">{SILK}<img class="still" src="{u('assets/img/still.jpg')}" alt="" width="796" height="434" loading="lazy"></div>
<section class="sec after-shelf"><div class="wrap">
 <div class="head2"><h2>50分のレッスンの流れ</h2><p>実際に話す時間と、理解を深める時間の両方を大切にしています</p></div>
 <div class="bar" role="img" aria-label="50分の時間配分。ウォームアップ10分、ロールプレイ20分、フィードバック・言い換え練習15分、振り返り5分"><div>ウォームアップ</div><div>ロールプレイ</div><div>フィードバック・言い換え練習</div><div>振り返り</div></div>
 <div class="scale" aria-hidden="true"><span style="left:0">0分</span><span style="left:20%">10分</span><span style="left:60%">30分</span><span style="left:90%">45分</span><span style="left:100%">50分</span></div>
 <ol class="steps">{st}</ol>
 <p class="note steps-note">※時間配分は目安です。目的や練習内容に応じて調整します</p>
 <div class="ex">
  <div><h3>練習の一例：|会議で意見を求められたとき</h3><img class="ex-ph" src="{u('assets/img/note.jpg')}" alt="" width="698" height="288" loading="lazy"></div>
  <div class="conv">
   <div class="q"><p class="who-l">相手</p><p class="en" lang="en">“What’s your take on this?”</p><p class="ja">「これについて、どう思いますか？」</p></div>
   <div class="a"><p class="who-l">あなた</p><p class="en" lang="en">“I’d suggest waiting until Q3. That would give us more time to prepare.”</p><p class="ja">「第3四半期まで待つことを提案します。そうすれば、準備の時間をより多く確保できます」</p></div>
   <p class="after">意見を短く示し、理由を添える。こうした伝え方を、受講者の業務や状況に置き換えて練習します</p>
  </div>
 </div>
</div></section>
{closing()}'''
page('lessons/', 'レッスン内容｜Camino English', 'Business English、Everyday English、Pronunciation & Expression、Interview & Speaking Test Preparation。目的・使用場面に応じたマンツーマンの英語レッスン', less,
     'lessons/', 'レッスン内容')

# ------------------------------------------------------------------ price
terms_rows = [
    ('お支払い', ['毎月末に、その月の料金の請求書をメールでお送りします', '翌月10日までに、銀行振込でお支払いください（振込手数料はお客さまのご負担となります）']),
    ('日程の変更', ['レッスン開始の24時間前までにご連絡いただければ、無料で日程を変更できます']),
    ('キャンセル', ['開始24時間前を過ぎてからのキャンセルや、ご連絡のない欠席は、1回分の受講として扱います']),
    ('月額プランの回数', ['その月に受講できなかった回数は、翌月末まで振り替えて受講できます']),
    ('講師都合のお休み', ['振替日を設定します。振替が難しい場合は、その回の料金はいただきません']),
    ('プランの変更・休会・退会', ['前月末までにご連絡いただければ、翌月から変更できます', '最低契約期間や解約金はありません']),
]
tr = ''.join(f'<div><dt>{t}</dt><dd><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></dd></div>' for t, xs in terms_rows)
facts_rows = [('入会金・教材費', 'なし'), ('契約期間', '定めなし（月単位で変更・休会・退会できます）'),
              ('レッスン時間', '平日 9:00〜17:00（日本時間）。最終レッスンの開始は16:00、土日・祝日と年末年始はお休み'),
              ('受講方法', 'Zoom または Google Meet'), ('レッスン内容', 'どの内容も同じ料金')]
pf = ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in facts_rows)
route = [('フォームからお申し込み', '第3希望までの日時を選んでお送りください。2営業日以内に、メールで日程をご連絡します'),
         ('無料カウンセリング（30分）', '現在の英語力、学習目的、英語を使用する場面などをお伺いし、レッスン内容や受講方法をご案内します'),
         ('レッスン開始', '内容と料金をご確認いただいたうえで、初回の日程を決めてレッスンを始めます')]
rt = ''.join(f'<li><span class="n">{k}</span><h3>{t}</h3><p>{d}</p></li>' for k, (t, d) in enumerate(route, 1))
pr = f'''{phead('料金', 'どのレッスン内容も同じ料金です。表示価格はすべて税込です')}
<section class="sec tight"><div class="wrap price-grid">
 {plan_table()}
 <dl class="kv side">{pf}</dl>
</div></section>
<section class="sec" id="policy"><div class="wrap">
 <div class="head2"><h2>お支払い・日程の変更</h2></div>
 <dl class="kv">{tr}</dl>
</div></section>
<section class="sec"><div class="wrap">
 <div class="head2"><h2>受講までの流れ</h2></div>
 <ol class="route">{rt}</ol>
</div></section>
{closing()}'''
page('price/', '料金｜Camino English', '単発レッスン1回50分6,000円、月4回プラン22,000円、月8回プラン40,000円（すべて税込）。入会金・教材費なし、契約期間の定めなし。レッスン時間は平日9:00〜17:00', pr,
     'price/', '料金')

# ------------------------------------------------------------------ tutor
tut = f'''{phead('講師紹介')}
<section class="sec tight"><div class="wrap tutor">
 <figure class="tp"><img src="{u('assets/img/tutor.jpg')}" alt="講師 髙島宏樹" width="1254" height="1254"><figcaption><b>{NAME}</b><span lang="en">Hiroki Takashima</span><small>英語・日本語（ともに母語）</small></figcaption></figure>
 <div class="msg">
  <h2>経歴</h2>
  <div class="txt">
   <p>神戸のインターナショナルスクールで学び、国際バカロレア（IB）を取得。早稲田大学を卒業後、University College London（UCL）で修士号を取得。グローバルコンサルティングファーム（PwC、Roland Berger、McKinsey）に勤務し、英語での会議、プレゼンテーション、海外拠点との協業を経験。約10年間の家庭教師経験もあり、英語を母語とする立場と、日本語話者に指導する立場の双方からレッスンを行っています</p>
  </div>
  <h2 class="msg-h">指導について</h2>
  <div class="txt">
   <p>レッスンでは、文法的な正しさに加えて、語彙の選択、表現の強さ、場面に対する適切さを扱います。英語で表現しにくい内容は、日本語で説明していただいて構いません</p>
   <p>日本語の表現を英語に置き換える際の違いや、発音の要因は、日本語で具体的に説明します。業務で英語を使う方には、会議やプレゼンテーション、面接など、実際の場面を想定して指導します</p>
  </div>
  {FACTS}
 </div>
</div></section>
{closing()}'''
page('tutor/', '講師紹介｜Camino English', '講師 髙島宏樹。英語と日本語の両方を母語とし、国際バカロレア（IB）を取得。グローバルコンサルティングファームでの勤務経験と約10年の指導経験をもとに、社会人向けの英語レッスンを行っています', tut,
     'tutor/', '講師紹介')

# ------------------------------------------------------------------ faq
FAQ = [
    ('レッスンについて', [
        ('講師の英語と日本語のレベルを教えてください', ['英語と日本語の両方を母語としています。神戸のインターナショナルスクールで学び、国際バカロレア（IB）を取得しました。', '日本語話者が誤解しやすい表現や発音の要因を、日本語で説明できます']),
        ('英語に自信がなくても受講できますか？', ['はい。現在のレベルに合わせて、必要に応じて日本語も使いながら進めます。最初から流暢に話す必要はありません。', 'まずは無料カウンセリングで、英語を使いたい場面や、不安に感じていることをお聞かせください']),
        ('レッスン中に日本語で質問できますか？', ['はい。言いたいことを英語にできないときや、文法・表現の違いを確認したいときは、日本語で質問できます。', '内容を理解したうえで、英語で伝える練習につなげていきます']),
        ('発音やアクセントも直してもらえますか？', ['はい。単語のアクセントの位置、文の中で強調する言葉、音のつながりなど、ひとりでは気づきにくい点を、講師がその場で聞き取ってお伝えします。', '会議や面接など、実際に話す内容を使って練習することもできます']),
        ('仕事以外の英会話も練習できますか？', ['はい。旅行、海外生活、趣味、海外の友人との会話などにも対応しています。', '仕事の英語と日常英会話を組み合わせて受講することもできます']),
        ('AI英会話アプリとの違いは何ですか？', ['講師が受講者の目的や業務・生活の背景を伺ったうえで、会話の内容に応じてフィードバックします。', '「この相手にはどう伝えるべきか」「本来伝えたい内容は何か」を日本語で確認しながら、表現や話の構成を検討できます']),
        ('毎回同じ講師が担当しますか？', ['はい。すべてのレッスンを、講師の髙島が担当します。', '目標やこれまでに練習した表現を踏まえて、前回の続きから練習できます']),
    ]),
    ('受講時間・受講環境', [
        ('レッスンは何時に受けられますか？', ['平日（土日・祝日、年末年始を除く）の9:00〜17:00です。最終レッスンの開始は16:00です。', '在宅勤務の合間や、お子さまの登校中など、日中の時間にご利用ください']),
        ('海外からも受講できますか？', ['はい。ZoomまたはGoogle Meetを利用したオンラインレッスンのため、海外からも受講いただけます。', 'レッスン時間は日本時間の平日9:00〜17:00です。お住まいの地域との時差を踏まえて日程を調整しますので、お申し込み時に国・地域をお知らせください']),
        ('レッスンに必要なものは何ですか？', ['ZoomまたはGoogle Meetが利用できる端末、安定したインターネット接続、マイク・カメラをご用意ください。', '画面や資料を確認しやすい、パソコンでの受講をおすすめします']),
    ]),
    ('料金・お申し込み', [
        ('無料カウンセリングでは、どのようなことを相談できますか？', ['学習目的、英語を使う場面、これまでの学習経験、現在のお悩みなどをご相談いただけます。', 'レッスンの進め方や料金に関するご質問も承ります。受講を検討している段階でもお申し込みいただけます']),
        ('入会金や教材費はかかりますか？', ['いいえ。入会金・教材費はかかりません。お支払いいただくのは、レッスンの料金のみです']),
        ('日程の変更やキャンセルはできますか？', ['レッスン開始の24時間前までにご連絡いただければ、無料で日程を変更できます。', '24時間前を過ぎてからのキャンセルや、ご連絡のない欠席は、1回分の受講として扱います']),
        ('月額プランはいつでもやめられますか？', ['はい。最低契約期間や解約金はありません。', '前月末までにご連絡いただければ、翌月から変更・休会・退会できます']),
        ('支払い方法を教えてください', ['毎月末に、その月の料金の請求書をメールでお送りします。', '翌月10日までに、銀行振込でお支払いください（振込手数料はお客さまのご負担となります）']),
    ]),
]
fq = ''
qa_ld = []
for g, items in FAQ:
    rows = ''.join(f'<details><summary>{q}</summary><div class="ans"><div>{"".join(f"<p>{x}</p>" for x in a)}</div></div></details>' for q, a in items)
    fq += f'<section class="faq-g"><h2>{g}</h2><div class="faq">{rows}</div></section>'
    qa_ld += [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': text(''.join(a)).rstrip('。')}} for q, a in items]
fpage = f'''{phead('よくある質問')}
<section class="sec tight"><div class="wrap faq-wrap">{fq}</div></section>
{closing()}'''
page('faq/', 'よくある質問｜Camino English', 'Camino Englishのよくある質問。英語に自信がなくても受講できるか、日本語で質問できるか、レッスン時間、海外からの受講、料金やキャンセルについて', fpage,
     'faq/', 'よくある質問', ld={'@type': 'FAQPage', 'mainEntity': qa_ld})

# ------------------------------------------------------------------ contact
plan_opts = [(k, n, f'¥{a} / {p}（税込）') for k, n, _, a, p, _, _, _ in PLANS] + [('undecided', 'まだ決めていない', 'カウンセリングで相談する')]
pk = ''.join(f'<label class="pk"><input type="radio" name="plan" value="{n}" data-key="{k}" data-price="{s}"><b>{n}</b><span>{s}</span></label>' for k, n, s in plan_opts)
topics = ['Business English（会議・プレゼンテーションなど）', 'Everyday English（日常会話・旅行など）', 'Pronunciation & Expression（発音・表現）',
          'Interview & Speaking Test Preparation（面接・試験）', 'まだ決まっていない', 'その他']
ck = ''.join(f'<label class="ck"><input type="checkbox" name="topic" value="{o}">{o}</label>' for o in topics)
levels = ['英語を話す機会はほとんどない', '簡単な日常会話ならできる', '仕事で英語を使っている', '不自由なく話せるが、さらに磨きたい', 'わからない']
lv = '<option value="">選択してください</option>' + ''.join(f'<option>{x}</option>' for x in levels)
times = ['9:00〜11:00', '11:00〜13:00', '13:00〜15:00', '15:00〜17:00']
to = '<option value="">時間帯</option>' + ''.join(f'<option>{x}</option>' for x in times)


def slot(n):
    req = '<span class="req">必須</span>' if n == 1 else '<span class="opt">任意</span>'
    return f'''<div class="slot" id="slot{n}">
     <span class="slot-n">第{n}希望{req}</span>
     <div class="dp"><button class="dp-btn dp-empty" type="button" aria-haspopup="dialog" aria-label="第{n}希望の日付を選ぶ"><span class="dp-label">日付を選ぶ</span>{CAL}</button><input type="hidden" id="f-d{n}"></div>
     <select id="f-t{n}" aria-label="第{n}希望の時間帯">{to}</select>
     <p class="err">日付と時間帯をお選びください</p>
    </div>'''


con = f'''{phead('無料カウンセリング', '現在の英語力、学習目的、英語を使用する場面などをお伺いします。30分のオンライン相談を通じて、レッスン内容や受講方法をご案内します')}
<section class="sec tight"><div class="wrap contact">
 <aside class="c-side">
  <h2>ご相談の例</h2>
  <ul class="voices"><li>会議で、もう少し自信を持って発言したい</li><li>英語面接に向けて、経験や強みを整理したい</li><li>発音が通じているか確かめたい</li></ul>
  <p>相談のみでも構いません。受講をお勧めする連絡はいたしません</p>
  <ol class="c-steps"><li><span>1</span>このフォームから、|ご希望の日時をお送りください</li><li><span>2</span>2営業日以内に、|メールで日程をご連絡します</li><li><span>3</span>Zoom または Google Meet で、|30分お話しします</li></ol>
 </aside>
 <div class="c-main">
  <form class="form" id="enquiry" novalidate>
   <p class="picked" id="f-picked" hidden></p>
   <h2 class="form-sec"><span class="n">01</span>お客さま情報</h2>
   <div class="field" id="fld-name"><label for="f-name">お名前<span class="req">必須</span></label><input type="text" id="f-name" autocomplete="name" placeholder="例：山田 花子"><p class="err">お名前をご入力ください</p></div>
   <div class="two">
    <div class="field" id="fld-email"><label for="f-email">メールアドレス<span class="req">必須</span></label><input type="email" id="f-email" autocomplete="email" inputmode="email" placeholder="例：hanako@example.com"><p class="err">メールアドレスを正しくご入力ください</p></div>
    <div class="field" id="fld-email2"><label for="f-email2">メールアドレス（確認用）<span class="req">必須</span></label><input type="email" id="f-email2" autocomplete="off" inputmode="email" onpaste="return false" ondrop="return false"><p class="err">メールアドレスが一致しません</p></div>
   </div>
   <div class="field"><label for="f-where">お住まいの国・地域<span class="opt">任意</span></label><input type="text" id="f-where" autocomplete="country-name" placeholder="例：東京都／シンガポール"><p class="hint">海外にお住まいの方は、都市名もお知らせください</p></div>

   <h2 class="form-sec next"><span class="n">02</span>ご相談内容</h2>
   <div class="field" id="fld-plan"><span class="lbl">ご希望のプラン<span class="opt">任意</span></span><div class="plans-pick">{pk}</div></div>
   <div class="field"><span class="lbl">ご相談したいテーマ<span class="opt">任意・複数選択可</span></span><div class="checks">{ck}</div></div>
   <div class="field"><label for="f-level">現在の英語の状況<span class="opt">任意</span></label><select id="f-level">{lv}</select></div>
   <div class="field"><label for="f-msg">英語を使いたい場面・現在のお悩み<span class="opt">任意</span></label><textarea id="f-msg" placeholder="例：海外の同僚との会議で、意見を求められると言葉に詰まってしまう"></textarea></div>

   <h2 class="form-sec next"><span class="n">03</span>カウンセリングのご希望日時</h2>
   <p class="sec-note">平日 9:00〜17:00（日本時間）の中から、<b>第3希望まで</b>お選びください。日時は、こちらからのメールをもって確定します</p>
   <div class="slots">{slot(1)}{slot(2)}{slot(3)}</div>
   <p class="hint slots-hint">土日・祝日と年末年始は選べません</p>
   <div class="field when"><label for="f-when">日時についてのご要望<span class="opt">任意</span></label><input type="text" id="f-when" placeholder="例：火曜と木曜の午前が都合がよい"></div>
   <div class="field tool"><label for="f-tool">使用するツール<span class="opt">任意</span></label><select id="f-tool"><option value="">どちらでもよい</option><option>Zoom</option><option>Google Meet</option></select></div>

   <div class="agree" id="fld-agree">
    <p>ご入力いただいた情報は、お問い合わせへの回答と、カウンセリングの日程調整・実施のために利用します。詳しくは<a href="{u('privacy/')}">プライバシーポリシー</a>をご確認ください</p>
    <label><input type="checkbox" id="f-agree">個人情報の取り扱いに同意する<span class="req">必須</span></label>
    <p class="err">同意のうえ、お申し込みください</p>
   </div>
   <div class="send">
    <button class="btn btn-solid" type="submit">無料カウンセリングに申し込む</button>
    <p class="note">送信後、2営業日以内にメールでご連絡します</p>
   </div>
  </form>
  <div class="form-done" id="form-done" hidden tabindex="-1">
   <div class="fd-ic" aria-hidden="true">✓</div>
   <h2>お申し込みありがとうございます</h2>
   <p class="ka">内容を確認のうえ、|2営業日以内にメールでご連絡します。|カウンセリングの日時は、|そのメールをもって確定します</p>
   <p class="note">数日たってもメールが届かない場合は、迷惑メールフォルダをご確認いただくか、{MAIL} までご連絡ください</p>
  </div>
 </div>
</div></section>'''
page('contact/', '無料カウンセリングのお申し込み｜Camino English', 'Camino Englishの無料カウンセリング（30分・オンライン）のお申し込みフォーム。英語を使いたい場面や今のお悩みと、ご希望の日時をお送りください', con,
     None, '無料カウンセリング', js=True)

# ------------------------------------------------------------------ legal
def legal(path, title, inner, desc):
    t = title.replace('|', '')
    page(path, f'{t}｜Camino English', desc,
         f'{phead(title, leaf=False)}\n<section class="sec tight"><div class="wrap"><div class="legal">{inner}</div></div></section>', path, t)


legal('company/', '運営者情報', f'''<dl class="ltable">
 <div><dt>サービス名</dt><dd>Camino English</dd></div>
 <div><dt>運営者</dt><dd>{NAME}</dd></div>
 <div><dt>所在地</dt><dd>兵庫県神戸市</dd></div>
 <div><dt>メールアドレス</dt><dd>{MAIL}</dd></div>
 <div><dt>事業内容</dt><dd>オンライン・マンツーマン英会話レッスン</dd></div>
 <div><dt>レッスン時間</dt><dd>平日 9:00〜17:00（土日・祝日、年末年始を除く）</dd></div>
 <div><dt>お問い合わせ</dt><dd><a href="{u('contact/')}">お申し込み・お問い合わせフォーム</a></dd></div>
</dl>''', 'Camino Englishの運営者情報')

legal('tokushoho/', '特定商取引法に|基づく表記', f'''<dl class="ltable">
 <div><dt>販売事業者</dt><dd>{NAME}</dd></div>
 <div><dt>運営統括責任者</dt><dd>{NAME}</dd></div>
 <div><dt>所在地</dt><dd>請求があった場合には、遅滞なく開示いたします</dd></div>
 <div><dt>電話番号</dt><dd>請求があった場合には、遅滞なく開示いたします</dd></div>
 <div><dt>メールアドレス</dt><dd>{MAIL}</dd></div>
 <div><dt>サービス名</dt><dd>Camino English（オンライン・マンツーマン英会話）</dd></div>
 <div><dt>販売価格</dt><dd>単発レッスン（1回50分）：6,000円<br>月4回プラン：22,000円（月額）<br>月8回プラン：40,000円（月額）<br>表示価格はすべて税込です</dd></div>
 <div><dt>商品代金以外の必要料金</dt><dd>銀行振込の手数料、インターネット接続にかかる通信料</dd></div>
 <div><dt>お支払い方法</dt><dd>銀行振込</dd></div>
 <div><dt>お支払い時期</dt><dd>毎月末に、その月の料金の請求書をメールでお送りします。翌月10日までにお支払いください</dd></div>
 <div><dt>役務の提供時期</dt><dd>無料カウンセリングのあと日程を調整し、ご予約いただいた日時にオンラインで提供します</dd></div>
 <div><dt>日程の変更・キャンセル</dt><dd>レッスン開始の24時間前までのご連絡で、無料で日程を変更できます。24時間前を過ぎてからのキャンセルや、ご連絡のない欠席は、1回分の受講として扱います</dd></div>
 <div><dt>解約・休会</dt><dd>月額プランに最低契約期間や解約金はありません。前月末までのご連絡で、翌月から変更・休会・退会できます</dd></div>
 <div><dt>返金</dt><dd>役務の性質上、受講済みのレッスンの返金はいたしかねます。講師の都合でレッスンを実施できず、振替も難しい場合は、その回の料金をいただきません</dd></div>
 <div><dt>動作環境</dt><dd>Zoom または Google Meet を利用できるパソコン・タブレット・スマートフォン、安定したインターネット接続、マイク・カメラ</dd></div>
</dl>''', 'Camino Englishの特定商取引法に基づく表記')

legal('privacy/', 'プライバシーポリシー', f'''<p class="date">制定日：2026年11月29日</p>
<p>Camino English（以下「当方」といいます。）は、当方が提供するオンライン英会話レッスンその他のサービス（以下「本サービス」といいます。）における利用者の個人情報の取扱いについて、以下のとおりプライバシーポリシー（以下「本ポリシー」といいます。）を定めます</p>
<h2>第1条（個人情報）</h2>
<p>本ポリシーにおいて「個人情報」とは、個人情報の保護に関する法律（以下「個人情報保護法」といいます。）第2条第1項に定める個人情報をいいます</p>
<h2>第2条（取得する個人情報）</h2>
<p>当方は、お申し込みフォーム、電子メールその他の方法により、次の個人情報を取得します</p>
<ul><li>氏名、メールアドレス、お住まいの国・地域</li><li>ご希望のプラン、ご相談内容、英語の学習状況及びカウンセリング・レッスンのご希望日時</li><li>レッスンの受講記録及び料金のお支払いに関する情報</li></ul>
<h2>第3条（利用目的）</h2>
<p>当方は、取得した個人情報を次の目的のために利用します</p>
<ul><li>お問い合わせへの回答</li><li>無料カウンセリング及びレッスンの日程調整並びに提供</li><li>レッスン内容の提案及び学習状況の共有</li><li>料金の請求及び支払いの確認</li><li>本サービスの改善</li></ul>
<h2>第4条（第三者提供）</h2>
<p>当方は、法令に基づく場合を除き、本人の同意を得ることなく、個人情報を第三者に提供しません</p>
<h2>第5条（外部サービスの利用）</h2>
<p>当方は、お申し込みフォームの送信にフォーム送信サービス（Formspree）を利用しています。フォームに入力された情報は、同サービスを経由して当方に送信されます。また、当方は、利用者との連絡に電子メール（Gmail）を、レッスン及びカウンセリングの実施に Zoom 又は Google Meet を利用します</p>
<h2>第6条（安全管理措置）</h2>
<p>当方は、取り扱う個人情報の漏えい、滅失又は毀損の防止その他の個人情報の安全管理のために、必要かつ適切な措置を講じます</p>
<h2>第7条（開示、訂正、利用停止等）</h2>
<p>当方は、本人から個人情報の開示、訂正、追加、削除、利用停止又は消去の請求があった場合には、本人であることを確認したうえで、個人情報保護法その他の法令に従い、遅滞なく対応します</p>
<h2>第8条（本ポリシーの変更）</h2>
<p>当方は、必要に応じて本ポリシーを変更することがあります。変更後の本ポリシーは、本ウェブサイトに掲載した時点から効力を生じるものとします</p>
<h2>第9条（お問い合わせ窓口）</h2>
<p>本ポリシーに関するお問い合わせは、下記の窓口までお願いいたします</p>
<p class="contact-box">Camino English<br>運営者：{NAME}<br>メールアドレス：{MAIL}</p>
<p class="end">以上</p>''', 'Camino Englishのプライバシーポリシー')

legal('terms/', '利用規約', f'''<p class="date">制定日：2026年11月29日</p>
<p>この利用規約（以下「本規約」といいます。）は、Camino English（以下「当方」といいます。）が提供するオンライン英会話レッスン（以下「本サービス」といいます。）の利用条件を定めるものです。本サービスを利用する方（以下「利用者」といいます。）は、本規約に同意のうえ、本サービスを利用するものとします</p>
<h2>第1条（本サービスの内容）</h2>
<p>当方は、Zoom 又は Google Meet を利用したオンライン・マンツーマン英会話レッスン（1回50分。以下「レッスン」といいます。）及び無料カウンセリングを提供します。レッスンの時間帯は、日本時間の平日9時から17時（土日・祝日及び年末年始を除きます。）とします</p>
<h2>第2条（利用契約の成立）</h2>
<p>本サービスの利用契約は、利用者が無料カウンセリングの後にレッスンの受講を申し込み、当方がこれを承諾した時に成立します</p>
<h2>第3条（料金）</h2>
<p>レッスンの料金は、次のとおりとします。料金はすべて消費税を含みます。入会金及び教材費はかかりません</p>
<ul><li>単発レッスン：1回6,000円</li><li>月4回プラン：月額22,000円</li><li>月8回プラン：月額40,000円</li></ul>
<h2>第4条（お支払い）</h2>
<p>当方は、毎月末に、その月の料金の請求書を電子メールで送付します。利用者は、翌月10日までに、当方が指定する銀行口座への振込により支払うものとします。振込手数料は利用者の負担とします</p>
<h2>第5条（レッスンの日程の変更及びキャンセル）</h2>
<ol><li>利用者は、レッスン開始の24時間前までに当方に連絡することにより、無料でレッスンの日程を変更することができます</li><li>レッスン開始の24時間前を過ぎてからのキャンセル及び連絡のない欠席は、1回分のレッスンを受講したものとして取り扱います</li><li>月4回プラン及び月8回プランにおいて、その月に受講できなかった回数は、翌月末まで振り替えて受講することができます</li></ol>
<h2>第6条（プランの変更、休会及び退会）</h2>
<p>利用者は、前月末までに当方に連絡することにより、翌月からプランの変更、休会又は退会をすることができます。最低契約期間及び解約金はありません</p>
<h2>第7条（受講環境）</h2>
<p>利用者は、自らの費用と責任において、レッスンを受講するために必要な端末及び通信環境を用意するものとします。利用者の通信環境の不具合によりレッスンの全部又は一部を受講できなかった場合、当該レッスンは受講したものとして取り扱います</p>
<h2>第8条（当方の都合による休講）</h2>
<p>当方の都合によりレッスンを実施できない場合、当方は振替日を設定します。振替が難しい場合は、当該レッスンの料金を請求しないものとし、支払済みのときは返金します</p>
<h2>第9条（禁止事項）</h2>
<p>利用者は、本サービスの利用にあたり、次の行為をしてはなりません</p>
<ul><li>当方の許可なく、レッスンを録画又は録音すること</li><li>当方の許可なく、レッスンで使用した資料を第三者に提供すること</li><li>当方又は第三者を誹謗中傷し、又はその名誉若しくは信用を傷つける行為</li><li>法令又は公序良俗に違反する行為</li></ul>
<h2>第10条（本規約の変更）</h2>
<p>当方は、必要に応じて本規約を変更することがあります。変更後の本規約は、本ウェブサイトに掲載した時点から効力を生じるものとします</p>
<h2>第11条（準拠法及び管轄裁判所）</h2>
<p>本規約は日本法に準拠します。本サービスに関して紛争が生じた場合には、神戸地方裁判所を第一審の専属的合意管轄裁判所とします</p>
<p class="end">以上</p>''', 'Camino Englishの利用規約')

# ------------------------------------------------------------------ sitemap
pages = [''] + [h for h, _ in TABS] + ['contact/'] + [h for h, _ in LEGAL]
sm_path = os.path.join(ROOT, 'sitemap.xml')
sm = open(sm_path, encoding='utf-8').read()
sm = re.sub(r'<url><loc>https://caminotutor\.com/english/[^<]*</loc>.*?</url>\n', '', sm)
PUBLIC = False  # set True when Camino English goes live again (also remove 'english' from .vercelignore)
entries = ''.join(f'<url><loc>{SITE}{u(p)}</loc><lastmod>{LASTMOD}</lastmod></url>\n' for p in pages) if PUBLIC else ''
sm = sm.replace('</urlset>', entries + '</urlset>')
with open(sm_path, 'w', encoding='utf-8') as f:
    f.write(sm)

print('built', len(pages), 'pages')
