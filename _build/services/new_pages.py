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


ICON = {
 'aa': '<path d="M2.5 18 7 6l4.5 12"/><path d="M4.2 13.8h5.6"/><circle cx="17" cy="14.6" r="3.4"/><path d="M20.4 11.2V18"/>',
 'wave': '<path d="M3 10.5v3M6.5 8v8M10 5v14M13.5 8v8M17 10v4M20.5 11.2v1.6"/>',
 'pencil': '<path d="M4 20l1.1-4.2L15.6 5.3a2 2 0 0 1 2.8 0l.3.3a2 2 0 0 1 0 2.8L8.2 18.9z"/><path d="M13.8 7.1l3.1 3.1"/><path d="M13 20.5h7"/>',
 'book': '<path d="M3 5.6c3-1.1 6-.9 9 1.2 3-2.1 6-2.3 9-1.2v13c-3-1.1-6-.9-9 1.2-3-2.1-6-2.3-9-1.2z"/><path d="M12 6.8v13"/>',
 'clip': '<rect x="5" y="4.5" width="14" height="16.5" rx="2"/><path d="M9 4.5V3h6v1.5"/><path d="M8.8 12.6l2.2 2.2 4.2-4.4"/>',
 'chat': '<path d="M4 6.5h9a2 2 0 0 1 2 2V13a2 2 0 0 1-2 2H8l-3.5 3v-3H4a2 2 0 0 1-2-2V8.5a2 2 0 0 1 2-2z"/><path d="M15 9.5h5a2 2 0 0 1 2 2V16a2 2 0 0 1-2 2h-.5v3L16 18h-3"/>',
 'people': '<circle cx="8" cy="8" r="2.8"/><circle cx="16.5" cy="9" r="2.3"/><path d="M3 19.5c.5-3.2 2.4-5 5-5s4.5 1.8 5 5"/><path d="M13.6 19.5c.4-2.6 1.6-4 3.1-4 1.6 0 2.8 1.4 3.3 4"/>',
 'reply': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1.1-4.6A8 8 0 1 1 21 12z"/><path d="M9 10.5h6M9 13.5h4"/>',
 'letter': '<rect x="3" y="5.5" width="18" height="13.5" rx="2"/><path d="M3.6 6.6l8.4 6.2 8.4-6.2"/>',
 'steps': '<path d="M3.5 20.5h4.5v-4.5h4.5v-4.5h4.5V7"/><path d="M17 7V2.8l3.6 1.6L17 6"/>',
 'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8 14h2M14 14h2M8 17.5h2"/>',
 'school': '<path d="M3 21h18"/><path d="M5 21V10l7-5 7 5v11"/><path d="M10 21v-5h4v5"/><circle cx="12" cy="10.5" r="1.6"/>',
 'pin': '<path d="M12 21s-6.2-5.6-6.2-10.4a6.2 6.2 0 1 1 12.4 0C18.2 15.4 12 21 12 21z"/><circle cx="12" cy="10.6" r="2.2"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
}


def svg(name, size=24, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<svg{c} viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


def _route_map():
    """The route map from the home page (#area), so both stay the same."""
    h = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    a = h.index('<figure class="am-fig">'); b = h.index('</figure>', a) + len('</figure>')
    return h[a:b].replace('<svg class="amap"', '<svg class="amap" aria-hidden="true" focusable="false"', 1)



def _stations():
    """The city and station lists from the home page (#area), copied as they are."""
    h = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    a = h.index('<div class="area-cities">'); b = h.index('<p class="area-note">', a)
    return '<div class="ent-st">' + h[a:b] + '</div>'


AREA = ('<div class="ent-areabox">'
        '<ul class="ent-where">'
        '<li><span class="ent-ic">' + svg('pin') + '</span><b>対面授業</b><span class="d">神戸・芦屋・西宮・大阪</span></li>'
        '<li><span class="ent-ic">' + svg('globe') + '</span><b>オンライン</b><span class="d">全国・海外</span></li>'
        '</ul>' + _route_map() + '</div>')

PAGES = [
 dict(plan='plan-kikoku', slug='english', color='#8a5a2b', tint='#f6efe7', crumb='英語指導・英会話',
  title='英語指導・英会話｜フォニックス・発音・学校の英語授業｜神戸・芦屋・西宮・オンライン｜Camino',
  h1='英語指導・英会話',
  desc='神戸・芦屋・西宮・大阪で、小学生から高校生までの英語指導・英会話を行う家庭教師。英語と日本語の両方を母語とするバイリンガル講師が、フォニックス・発音・スペリングから、学校の英語の授業や定期テスト、英会話まで、マンツーマンで指導します。日本の学校に通うお子さまも対象。英語以外の教科は扱っていません。オンライン対応',
  lead='神戸・芦屋・西宮・大阪で、小学生から高校生までの英語指導・英会話を行う家庭教師です。英語と日本語の両方を母語とするバイリンガル講師が、マンツーマンで指導します。日本の学校に通うお子さま、帰国子女やインター生など、英語を伸ばしたいお子さまが対象です。指導は英語のみで、英語以外の教科は扱っておりません',
  hero='chat', items=[('フォニックス','文字と音のつながり','aa'),('発音','口や舌の動かし方、アクセント、イントネーション','wave'),('スペリング・語彙','音とつづりの規則、使える語彙','pencil'),
         ('リーディング・ライティング','英語の本の読解、エッセイ・作文','book'),('学校の英語の授業・定期テスト','教科書に沿った学習と復習','clip'),('英会話・ディスカッション・プレゼンテーション','英語で考えを伝える練習','chat')],
  card=('小学生〜高校生','英語指導・英会話','フォニックス・発音から学校の英語授業まで。60分¥10,000〜')),
 dict(plan='plan-admissions', slug='international-school-admissions', color='#8a5a2b', tint='#f6efe7', crumb='インター受験対策',
  title='インター受験対策｜英語面接の練習・アプリケーションレター｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='インター受験対策',
  desc='神戸・芦屋・西宮・大阪で、インターナショナルスクールの受験対策を行う家庭教師。インターナショナルスクール出身のバイリンガル講師が、お子さまの英語面接の練習と、保護者の方が提出するアプリケーションレターの準備をサポートします。オンライン対応',
  lead='神戸・芦屋・西宮・大阪で、インターナショナルスクールの受験対策を行う家庭教師です。インターナショナルスクール出身のバイリンガル講師が、お子さまの英語面接の練習と、保護者の方が提出するアプリケーションレターの準備をサポートします',
  hero='school', items=[('英語面接の練習','自己紹介や好きなこと、学校生活についての受け答え','people'),('受け答えの英語','質問の聞き取りと、短く分かりやすい答え方','reply'),
         ('アプリケーションレター','構成と英語の表現','letter'),('入学に向けた英語の準備','現在の英語力の確認と、取り組む内容','steps')],
  card=('保護者・お子さま','インター受験対策','英語面接の練習とアプリケーションレター。60分¥15,000')),
 dict(plan='plan-admissions-consult', slug='admissions-consultation', color='#0f6b70', tint='#e9f4f3', crumb='インター受験相談', h2='ご相談いただける内容',
  title='インター受験相談｜保護者の方向け・出願準備と面接の相談｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='インター受験相談',
  desc='インターナショナルスクールへの入学を検討している保護者の方向けの個別相談。インターナショナルスクール出身の講師が、出願準備の進め方や面接・アプリケーションレターへの備え、入学後の英語学習についてご相談に応じます。神戸・芦屋・西宮・大阪・オンライン',
  lead='インターナショナルスクールへの入学を検討している保護者の方向けの個別相談です。インターナショナルスクール出身の講師が、神戸・芦屋・西宮・大阪での対面、またはオンラインでご相談に応じます',
  hero='reply', items=[('出願準備の進め方','スケジュールと、ご家庭で準備しておくこと','cal'),('面接への備え','お子さまの面接・保護者面接','people'),
         ('アプリケーションレター','書く内容の整理','letter'),('入学後の学習','英語と日々の学習の準備','book')],
  card=('保護者の方','インター受験相談','出願準備・面接・アプリケーションレター。60分¥5,000')),
]

ENT_CSS = ('<style>'
  '.phero{position:relative;overflow:hidden}'
  '.ent-mark{position:absolute;right:max(60px,calc((100vw - 1180px)/2 + 76px));top:50%;transform:translateY(-50%);width:128px;height:128px;color:var(--c);opacity:.55;stroke-width:1.1}'
  '.ent-mark-c{position:absolute;right:max(20px,calc((100vw - 1180px)/2 + 30px));top:50%;transform:translateY(-50%);width:220px;height:220px;border-radius:50%;background:var(--ct);border:1px solid color-mix(in srgb,var(--c) 22%,transparent)}'
  '.phero .lead{max-width:min(760px,calc(100% - 280px))}'
  '.phero .wrap{position:relative;z-index:1}'
  '.ent>*{max-width:860px}'
  '.ent h2{display:flex;align-items:center;gap:14px;margin:4px 0 0;font-size:19px;font-weight:600}'
  '.ent h2::before{content:"";width:28px;height:2px;background:var(--c)}'
  '.ent-list{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:40px}'
  '.ent-list li{display:grid;grid-template-columns:48px 1fr;column-gap:16px;align-items:center;padding:18px 0;border-bottom:1px solid var(--rule,#d8e0ee)}'
  '.ent-ic{grid-row:1/span 2;width:48px;height:48px;border-radius:50%;background:var(--ct);color:var(--c);display:grid;place-items:center;transition:transform .25s}'
  '.ent-ic svg{width:24px;height:24px}'
  '.ent-list li:hover .ent-ic{transform:scale(1.06)}'
  '.ent-list b{font-weight:600;font-size:15.5px;line-height:1.55;color:var(--navy,#0b1f4b);align-self:end}'
  '.ent-list span.d{font-size:13.5px;line-height:1.7;color:var(--soft,#5c6984);align-self:start}'
  '.ent h2.ent-h2a{margin-top:64px}'
  '.ent-st{max-width:none!important;margin-top:8px}'
  '.area-cities{margin:40px 0 0;display:grid;grid-template-columns:200px minmax(0,1fr);gap:16px 40px;align-items:start}'
  '.area-cities h3,.area-sth{font-family:var(--mincho,serif);font-size:20px;font-weight:600;color:#0b1f4b;margin:0}'
  '.am-cities{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:12px 30px}'
  '.am-cities li{font-size:16px;color:#0b1f4b}.am-cities li b{font-weight:600}'
  '.am-cities li span{display:block;font-size:13px;color:#5c6984;margin-top:3px;line-height:1.6}'
  '.am-cities li:has(span){flex-basis:100%}'
  '.area-sth{margin:44px 0 18px}'
  '.sl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}'
  '.sl-col{background:#fff;border:1px solid #dbe5f4;border-radius:18px;padding:24px 24px 10px}'
  '.sl-col h3{display:flex;align-items:center;gap:10px;margin:0 0 14px;font-family:var(--mincho,serif);font-size:21px;font-weight:600;color:#0b1f4b}'
  '.sl-col h3 i{display:inline-block;width:26px;height:6px;border-radius:3px}'
  '.sl-jr h3 i{background:#1d5bd8}.sl-hk h3 i{background:#0b1f4b}.sl-hs h3 i{background:#5aa0e6}'
  '.sl-line{margin:0 0 16px}'
  '.sl-line h4{margin:0 0 7px;font-size:14px;font-weight:600;color:#0b1f4b;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px}'
  '.sl-line h4 small{font-size:12.5px;font-weight:400;color:#5c6984}'
  '.sl-line ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;row-gap:4px;font-size:14px;line-height:1.7;color:#27344f}'
  '.sl-line li{display:inline-flex;align-items:center}'
  '.sl-line li:not(:last-child)::after{content:"";display:inline-block;width:9px;height:1.5px;margin:0 6px;background:#b9c7de}'
  '.ent-areabox{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:0;align-items:stretch;margin-top:24px;max-width:none!important;background:#fff;border:1px solid #dbe5f4;border-radius:22px;overflow:hidden;box-shadow:0 24px 50px -40px rgba(11,31,75,.45)}'
  '.ent-areabox .am-fig{margin:0;border:0;border-radius:0;position:relative;background:#fdfcfa}'
  '.amap{display:block;width:100%;height:auto}.am-sea{fill:#e4eefc}'
  '.am-bay{font-family:var(--latin,Georgia,serif);font-style:italic;font-size:22px;fill:#7d9bd0;letter-spacing:.06em}'
  '.am-city{font-family:var(--mincho,serif);font-weight:600;font-size:27px;fill:#0b1f4b;opacity:.78;letter-spacing:.08em}'
  '.am-city.am-mt{font-size:17px;font-weight:500;fill:#8a97b0;opacity:1}'
  '.am-line{fill:none;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}'
  'path.am-jr{stroke:#1d5bd8}path.am-hk{stroke:#0b1f4b}path.am-hs{stroke:#5aa0e6}'
  'circle.am-st{fill:#fff;stroke-width:2.2}circle.am-jr{stroke:#1d5bd8}circle.am-hk{stroke:#0b1f4b}circle.am-hs{stroke:#5aa0e6}'
  '.am-lb{font-family:var(--ui,sans-serif);font-size:15px;font-weight:500;fill:#0b1f4b;paint-order:stroke;stroke:#fdfcfa;stroke-width:5px;stroke-linejoin:round}'
  '.am-key{position:absolute;left:18px;top:16px;list-style:none;margin:0;padding:8px 12px;display:flex;gap:14px;background:rgba(253,252,250,.92);border:1px solid #dbe5f4;border-radius:12px;font-size:12.5px;color:#0b1f4b}'
  '.am-key li{display:flex;align-items:center;gap:7px}.am-key i{display:inline-block;width:22px;height:5px;border-radius:3px}'
  '.k-jr{background:#1d5bd8}.k-hk{background:#0b1f4b}.k-hs{background:#5aa0e6}'
  '.ent-where{list-style:none;margin:0;padding:30px 34px;display:flex;flex-direction:column;justify-content:center;gap:0;background:var(--ct);border-right:1px solid #dbe5f4}'
  '.ent-where li{display:grid;grid-template-columns:52px 1fr;column-gap:16px;align-items:center;padding:20px 0}'
  '.ent-where li+li{border-top:1px solid color-mix(in srgb,var(--c) 20%,transparent)}'
  '.ent-where .ent-ic{width:52px;height:52px;background:#fff}'
  '.ent-where b{font-size:13px;font-weight:600;letter-spacing:.08em;color:var(--c);align-self:end}'
  '.ent-where .d{font-family:var(--mincho,serif);font-size:21px;font-weight:600;line-height:1.5;color:var(--navy,#0b1f4b);align-self:start}'
  '.ent .btn{display:inline-flex;align-items:center;gap:10px;margin-top:30px}'
  '.ent .btn svg{transition:transform .2s}.ent .btn:hover svg{transform:translateX(4px)}'
  '@media(max-width:900px){.ent-mark,.ent-mark-c{display:none}.phero .lead{max-width:none}.ent-areabox{grid-template-columns:1fr}.sl,.area-cities{grid-template-columns:1fr}.ent-where{border-right:0;border-bottom:1px solid #dbe5f4;padding:10px 24px}}@media(max-width:640px){.amap .am-lb{display:none}.amap .am-city{font-size:38px;opacity:.9}.amap .am-city.am-mt{display:none}.amap .am-bay{font-size:34px}.amap .am-line{stroke-width:9}.amap circle.am-st{display:none}.am-key{position:static;border:0;border-top:1px solid #dbe5f4;border-radius:0;justify-content:center;padding:10px}.ent-areabox{border-radius:16px}.sl-col{padding:20px 18px 6px}.ent-where .d{font-size:18px}}@media(max-width:760px){.ent-list{grid-template-columns:1fr}}'
  '@media(prefers-reduced-motion:reduce){.ent-ic,.ent .btn svg{transition:none}}'
  '</style>')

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
            {'@type': 'ListItem', 'position': 2, 'name': p['crumb'], 'item': url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, indent=1) + '</script>', s, count=1, flags=re.S)
    c, t = p['color'], p['tint']
    items = ''.join(f'<li><span class="ent-ic">{svg(k)}</span><b>{x}</b><span class="d">{y}</span></li>' for x, y, k in p['items'])
    main = f"""<main>
{ENT_CSS}
<section class="phero" style="--c:{c};--ct:{t}">
  <span class="ent-mark-c" aria-hidden="true"></span>{svg(p['hero'], 230, 'ent-mark')}
  <div class="wrap">
    <div class="crumb"><a href="/">Camino</a><span>›</span><span>{p['crumb']}</span></div>
    <div class="ph"><h1><small>サービス</small>{p['h1']}</h1></div>
    <p class="lead">{p['lead']}</p>
  </div>
</section>
<section class="sec first" style="--c:{c};--ct:{t}">
  <div class="wrap ent">
    <h2>{p.get('h2', '指導する内容')}</h2>
    <ul class="ent-list">{items}</ul>
    <h2 class="ent-h2a">対応エリア</h2>
    {AREA}
    {_stations()}
    <a class="btn btn-or" href="/#{p['plan']}">料金・お申し込みはプランへ{svg('arrow', 18)}</a>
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
sitemap()
print('built', len(PAGES), 'service pages')
