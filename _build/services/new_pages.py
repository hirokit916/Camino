# -*- coding: utf-8 -*-
"""Service pages added in Dec 2026 (英語指導・英会話 / インター受験対策 / インター受験相談).

Each page is a copy of /services/english-tests/ with its own head tags, JSON-LD and
<main>. Run from the repository root:  python3 _build/services/new_pages.py
Running it again rewrites these three pages only. It also adds them to sitemap.xml
and to the list on /services/.
"""
import json, os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://caminotutor.com'
TEMPLATE = os.path.join(ROOT, 'services', 'english-tests', 'index.html')
TODAY = '2026-12-03'
_UNUSED_TRIAL = ('<ol class="sv-flow rise"><li><b>ヒアリング（10分）</b><span>保護者・生徒</span>現在の英語力や学習状況、ご要望を伺います</li>'
              '<li><b>体験授業（40分）</b><span>生徒</span>実際の授業を体験していただきます</li>'
              '<li><b>ご提案（10分）</b><span>保護者・生徒</span>今後の学習方針と指導内容をご提案します</li></ol>'
              '<p class="muted">初回60分は無料です（対面の場合は交通費のみご負担いただきます）</p>')
NOT_COVERED = '日本の学校の英語以外の教科（国語・算数・数学・理科・社会など）は指導対象外です'

AREA = '<p class="ent-area">対面授業：神戸・芦屋・西宮・大阪　／　オンライン：全国・海外</p>'

PAGES = [
 dict(plan='plan-kikoku', slug='english', color='#8a5a2b', tint='#f6efe7', crumb='英語指導・英会話',
  title='英語指導・英会話｜フォニックス・発音・学校の英語授業｜神戸・芦屋・西宮・オンライン｜Camino',
  h1='英語指導・英会話',
  desc='神戸・芦屋・西宮・大阪で、小学生から高校生までの英語指導・英会話を行う家庭教師。英語と日本語の両方を母語とするバイリンガル講師が、フォニックス・発音・スペリングから、学校の英語の授業や定期テスト、英会話まで、マンツーマンで指導します。日本の学校に通うお子さまも対象。英語以外の教科は扱っていません。オンライン対応',
  lead='神戸・芦屋・西宮・大阪で、小学生から高校生までの英語指導・英会話を行う家庭教師です。英語と日本語の両方を母語とするバイリンガル講師が、マンツーマンで指導します。日本の学校に通うお子さま、帰国子女やインター生など、英語を伸ばしたいお子さまが対象です。指導は英語のみで、英語以外の教科は扱っておりません',
  items=[('フォニックス','文字と音のつながり'),('発音','口や舌の動かし方、アクセント、イントネーション'),('スペリング・語彙','音とつづりの規則、使える語彙'),
         ('リーディング・ライティング','英語の本の読解、エッセイ・作文'),('学校の英語の授業・定期テスト','教科書に沿った学習と復習'),('英会話・ディスカッション・プレゼンテーション','英語で考えを伝える練習')],
  card=('小学生〜高校生','英語指導・英会話','フォニックス・発音から学校の英語授業まで。60分¥10,000〜')),
 dict(plan='plan-admissions', slug='international-school-admissions', color='#8a5a2b', tint='#f6efe7', crumb='インター受験対策',
  title='インター受験対策｜英語面接の練習・アプリケーションレター｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='インター受験対策',
  desc='神戸・芦屋・西宮・大阪で、インターナショナルスクールの受験対策を行う家庭教師。インターナショナルスクール出身のバイリンガル講師が、お子さまの英語面接の練習と、保護者の方が提出するアプリケーションレターの準備をサポートします。オンライン対応',
  lead='神戸・芦屋・西宮・大阪で、インターナショナルスクールの受験対策を行う家庭教師です。インターナショナルスクール出身のバイリンガル講師が、お子さまの英語面接の練習と、保護者の方が提出するアプリケーションレターの準備をサポートします',
  items=[('英語面接の練習','自己紹介や好きなこと、学校生活についての受け答え'),('受け答えの英語','質問の聞き取りと、短く分かりやすい答え方'),
         ('アプリケーションレター','構成と英語の表現'),('入学に向けた英語の準備','現在の英語力の確認と、取り組む内容')],
  card=('保護者・お子さま','インター受験対策','英語面接の練習とアプリケーションレター。60分¥15,000')),
 dict(plan='plan-admissions-consult', slug='admissions-consultation', color='#0f6b70', tint='#e9f4f3', crumb='インター受験相談', h2='ご相談いただける内容',
  title='インター受験相談｜保護者の方向け・出願準備と面接の相談｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='インター受験相談',
  desc='インターナショナルスクールへの入学を検討している保護者の方向けの個別相談。インターナショナルスクール出身の講師が、出願準備の進め方や面接・アプリケーションレターへの備え、入学後の英語学習についてご相談に応じます。神戸・芦屋・西宮・大阪・オンライン',
  lead='インターナショナルスクールへの入学を検討している保護者の方向けの個別相談です。インターナショナルスクール出身の講師が、神戸・芦屋・西宮・大阪での対面、またはオンラインでご相談に応じます',
  items=[('出願準備の進め方','スケジュールと、ご家庭で準備しておくこと'),('面接への備え','お子さまの面接・保護者面接'),
         ('アプリケーションレター','書く内容の整理'),('入学後の学習','英語と日々の学習の準備')],
  card=('保護者の方','インター受験相談','出願準備・面接・アプリケーションレター。60分¥5,000')),
]

ENT_CSS = ('<style>.ent>*{max-width:760px}.ent h2{margin:44px 0 0;font-size:19px;font-weight:600}'
           '.ent-list{list-style:none;margin:14px 0 0;padding:0;border-top:1px solid var(--rule,#d8e0ee)}'
           '.ent-list li{padding:13px 0;border-bottom:1px solid var(--rule,#d8e0ee);font-size:15.5px;line-height:1.8}'
           '.ent-list b{font-weight:600;margin-right:12px}.ent-list span{color:var(--soft,#5c6984);font-size:14px}'
           '.ent-area{margin-top:26px;font-size:14px;color:var(--soft,#5c6984)}.ent .btn{margin-top:30px}</style>')

def build(p):
    s = open(TEMPLATE, encoding='utf-8').read()
    url = f'{SITE}/services/{p["slug"]}/'
    esc = html.escape
    s = re.sub(r'<title>.*?</title>', f'<title>{esc(p["title"])}</title>', s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(p['desc']), s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(p['desc']), s, count=1)
    s = re.sub(r'(<meta name="twitter:description" content=")[^"]*', lambda m: m.group(1) + esc(p['desc']), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(p['title']), s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + esc(p['title']), s, count=1)
    s = s.replace(f'{SITE}/services/english-tests/', url)
    s = s.replace(' class="on" aria-current="page"', '')
    s = s.replace(f'<a href="/services/{p["slug"]}/">', f'<a href="/services/{p["slug"]}/" class="on" aria-current="page">', 1)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', 'name': p['h1'], 'description': p['desc'], 'inLanguage': 'ja', 'url': url,
         'isPartOf': {'@id': f'{SITE}/#website'}, 'dateModified': TODAY},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Camino', 'item': f'{SITE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'サービス', 'item': f'{SITE}/services/'},
            {'@type': 'ListItem', 'position': 3, 'name': p['crumb'], 'item': url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, indent=1) + '</script>', s, count=1, flags=re.S)
    c, t = p['color'], p['tint']
    items = ''.join(f'<li><b>{x}</b><span>{y}</span></li>' for x, y in p['items'])
    main = f"""<main>
{ENT_CSS}
<section class="phero" style="--c:{c};--ct:{t}">
  <div class="wrap">
    <div class="crumb"><a href="/">Camino</a><span>›</span><a href="/services/">サービス</a><span>›</span><span>{p['crumb']}</span></div>
    <div class="ph"><h1><small>サービス</small>{p['h1']}</h1></div>
    <p class="lead">{p['lead']}</p>
  </div>
</section>
<section class="sec first" style="--c:{c};--ct:{t}">
  <div class="wrap ent">
    <h2>{p.get('h2', '指導する内容')}</h2>
    <ul class="ent-list">{items}</ul>
    {AREA}
    <a class="btn btn-or" href="/#{p['plan']}">料金・お申し込みはプランへ</a>
  </div>
</section>"""
    i = s.index('<main'); j = s.index('</main>')
    s = s[:i] + main + s[j:]
    d = os.path.join(ROOT, 'services', p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)


def sitemap():
    p = os.path.join(ROOT, 'sitemap.xml'); s = open(p, encoding='utf-8').read()
    for pg in PAGES:
        url = f'{SITE}/services/{pg["slug"]}/'
        if f'<loc>{url}</loc>' in s: continue
        entry = f'''  <url>
    <loc>{url}</loc>
    <lastmod>{TODAY}</lastmod>
    <xhtml:link rel="alternate" hreflang="ja" href="{url}"/>
  </url>
'''
        s = s.replace('</urlset>', entry + '</urlset>')
    open(p, 'w', encoding='utf-8').write(s)


def hub():
    p = os.path.join(ROOT, 'services', 'index.html'); s = open(p, encoding='utf-8').read()
    for pg in PAGES:
        href = f'/services/{pg["slug"]}/'
        if f'<a href="{href}">' in s: continue
        i, b, d = pg['card']
        card = f'<a href="{href}"><i>{i}</i><b>{b}</b><span>{d}</span></a>'
        anchor = '<a href="/services/consultation/">' if pg['slug'] == 'admissions-consultation' else '<a href="/services/english-tests/">'
        s = s.replace(anchor, card + anchor, 1)
    open(p, 'w', encoding='utf-8').write(s)


for pg in PAGES:
    build(pg)
sitemap(); hub()
print('built', len(PAGES), 'service pages')
