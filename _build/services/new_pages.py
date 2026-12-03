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
TRIAL_FLOW = ('<ol class="sv-flow rise"><li><b>ヒアリング（10分）</b><span>保護者・生徒</span>現在の英語力や学習状況、ご要望を伺います</li>'
              '<li><b>体験授業（40分）</b><span>生徒</span>実際の授業を体験していただきます</li>'
              '<li><b>ご提案（10分）</b><span>保護者・生徒</span>今後の学習方針と指導内容をご提案します</li></ol>'
              '<p class="muted">初回60分は無料です（対面の場合は交通費のみご負担いただきます）</p>')
NOT_COVERED = '日本の学校の英語以外の教科（国語・算数・数学・理科・社会など）は指導対象外です'

PAGES = [
 dict(plan='plan-kikoku', slug='english', color='#8a5a2b', tint='#f6efe7', crumb='英語指導・英会話',
  title='英語指導・英会話｜フォニックス・発音・学校の英語授業｜神戸・芦屋・西宮・オンライン｜Camino',
  h1='英語指導・英会話',
  desc='小学生から高校生までの英語指導・英会話。帰国子女のお子さまや、英語をもっと伸ばしたいお子さまに、英語と日本語の両方を母語とするバイリンガル講師が、フォニックス・発音・スペリングから、日本の学校の英語の授業や定期テスト、ディスカッションまで指導します。神戸・芦屋・西宮・大阪は対面、全国オンライン対応。60分¥10,000〜、初回60分無料',
  lead='英語と日本語の両方を母語とするバイリンガル講師が、英語に特化した指導を行います。海外生活やインターナショナルスクールで身につけた<b>英語力の維持・向上</b>から、<b>日本の学校の英語の授業や定期テスト対策</b>まで、一人ひとりの学習環境や目的に合わせて対応します',
  sections=[
   ('what','授業の内容',None,'<ul class="sj-top two rise">'+''.join(f'<li><b>{a}</b>：{b}</li>' for a,b in [
     ('フォニックス','文字と音の関係を基礎から学び、英語を正しく読んだり、書いたりするための土台を身につけます'),
     ('発音','口や舌の動かし方から、アクセントやイントネーションまで、実際の発音を確認しながら自然な英語の発音を身につけます'),
     ('スペリング・語彙','音とつづりの規則を理解しながら、単語を正確に書く力と、使いこなせる語彙を増やしていきます'),
     ('リーディング・ライティング','英語の本や文章の読解から、エッセイ・作文の構成、表現、文法まで、読む力と書く力を伸ばします'),
     ('学校の英語の授業・定期テスト','日本の学校で使用する教科書や授業内容に沿った学習から、定期テストに向けた復習・演習まで対応します'),
     ('ディスカッション・プレゼンテーション・英会話','自分の考えや意見を英語で伝える練習や、ディスカッション、プレゼンテーションの準備を通じて、実践的な英語力を養います')])+'</ul>'),
   ('price','料金','税込・授業料のみです','<div class="ewrap rise"><table class="etbl stk"><thead><tr><th>対象</th><th>料金（税込）</th></tr></thead><tbody>'
     '<tr><th>小学生</th><td data-l="料金（税込）">¥10,000 / 60分</td></tr><tr><th>中学生</th><td data-l="料金（税込）">¥12,000 / 60分</td></tr><tr><th>高校生</th><td data-l="料金（税込）">¥15,000 / 60分</td></tr></tbody></table></div>'
     f'<p class="muted">※{NOT_COVERED}<br>※英検・TOEFLなどの資格試験対策については、<a href="/services/english-tests/">資格対策</a>のページをご覧ください</p>'),
   ('trial','無料体験レッスンの流れ',None,TRIAL_FLOW)],
  faq=[('英語以外の教科も見てもらえますか？','いいえ。このプランは英語に特化しています。'+NOT_COVERED),
       ('英会話だけのレッスンもできますか？','はい。会話やディスカッションを中心に、英語で話す機会を保つためのレッスンにも対応します'),
       ('授業は英語で行いますか？','基本は英語で行い、文法や表現の違いなど、日本語で説明したほうが分かりやすい内容は日本語で補足します'),
       ('オンラインでも受けられますか？','はい。神戸・芦屋・西宮・大阪は対面、それ以外の地域や海外からはオンラインで受講いただけます')],
  nxt=[('/services/international-school-admissions/','インター受験対策','英語面接・アプリケーションレター'),('/services/english-tests/','英検・TOEFL・IELTS・TOEIC対策','目標スコアに向けた個別対策')],
  cta=('まずは無料体験レッスンから','初回60分は無料です。お子さまの英語力やご要望を伺ったうえで、実際の授業を体験していただきます','プランを見て申し込む'),
  card=('小学生〜高校生','英語指導・英会話','フォニックス・発音から学校の英語授業まで。60分¥10,000〜')),
 dict(plan='plan-admissions', slug='international-school-admissions', color='#8a5a2b', tint='#f6efe7', crumb='インター受験対策',
  title='インター受験対策｜英語面接の練習・アプリケーションレター｜神戸・大阪・オンライン｜Camino',
  h1='インター受験対策',
  desc='インターナショナルスクールの入学に向けた個別対策。お子さまの英語面接の練習と、保護者の方が提出するアプリケーションレターの書き方をサポートします。インター出身のバイリンガル講師が担当。年齢に関わらず60分¥15,000。神戸・大阪は対面、全国オンライン対応',
  lead='インターナショナルスクールの入学に向けて、<b>お子さまの英語面接の練習</b>と、<b>保護者の方が提出するアプリケーションレターの書き方</b>をサポートします。インターナショナルスクール出身の講師が担当します。年齢に関わらず同じ料金です',
  sections=[
   ('what','授業の内容',None,'<ul class="sj-top two rise">'+''.join(f'<li><b>{a}</b>：{b}</li>' for a,b in [
     ('英語面接の練習','自己紹介や好きなこと、学校生活についての質問に、自分の言葉で答える練習を行います'),
     ('受け答えの英語','質問を聞き取る力と、短い文で分かりやすく答えるための表現を身につけます'),
     ('アプリケーションレター','保護者の方が提出する志望理由やお子さまの紹介について、構成と英語の表現を一緒に整えます'),
     ('英語力の確認','現在の英語力を確認し、入学までに取り組むとよい内容をご提案します')])+'</ul>'
     '<p class="muted">選考の内容や提出書類は学校によって異なります。出願先の学校が公表している募集要項をご確認ください</p>'),
   ('price','料金','税込・授業料のみです','<div class="ewrap rise"><table class="etbl stk"><thead><tr><th>プラン</th><th>料金（税込）</th><th>内容</th></tr></thead><tbody>'
     '<tr><th>インター受験対策</th><td data-l="料金（税込）">¥15,000 / 60分</td><td data-l="内容">年齢に関わらず同じ料金です</td></tr></tbody></table></div>'
     '<p class="muted">保護者の方のみのご相談は、<a href="/services/admissions-consultation/">インター受験相談</a>（60分¥5,000）をご利用ください</p>')],
  faq=[('何歳から受けられますか？','年齢に関わらず対応します。お子さまの年齢と英語力に合わせて、面接の練習内容を調整します'),
       ('アプリケーションレターを代わりに書いてもらえますか？','代筆は行っておりません。保護者の方が書かれた内容をもとに、構成や英語の表現を一緒に整えます'),
       ('オンラインでも受けられますか？','はい。神戸・芦屋・西宮・大阪は対面、それ以外の地域や海外からはオンラインで受講いただけます')],
  nxt=[('/services/admissions-consultation/','インター受験相談','保護者の方向け。60分¥5,000'),('/services/english/','英語指導・英会話','フォニックス・発音から学校の英語授業まで')],
  cta=('インター受験対策のご相談','お子さまの年齢や英語力、出願の予定をお聞かせください。進め方をご提案します','プランを見て申し込む'),
  card=('保護者・お子さま','インター受験対策','英語面接の練習とアプリケーションレター。60分¥15,000')),
 dict(plan='plan-admissions-consult', slug='admissions-consultation', color='#0f6b70', tint='#e9f4f3', crumb='インター受験相談',
  title='インター受験相談｜保護者の方向け・出願準備と面接の相談｜神戸・オンライン｜Camino',
  h1='インター受験相談',
  desc='インターナショナルスクールへの入学を検討している保護者の方向けの個別相談。出願準備の進め方、面接やアプリケーションレターへの備え、入学後の英語学習について、インターナショナルスクール出身の講師がご相談に応じます。60分¥5,000、オンライン対応',
  lead='インターナショナルスクールへの入学を検討している<b>保護者の方向け</b>の個別相談です。出願準備の進め方や、面接・アプリケーションレターへの備え、入学後の英語学習について、インターナショナルスクール出身の講師がご相談に応じます',
  sections=[
   ('what','ご相談いただける内容',None,'<ul class="sj-top two rise">'+''.join(f'<li><b>{a}</b>：{b}</li>' for a,b in [
     ('出願準備の進め方','出願までのスケジュールと、ご家庭で準備しておくことを整理します'),
     ('面接への備え','お子さまの面接や保護者面接に向けて、準備しておくとよい点をお伝えします'),
     ('アプリケーションレター','保護者の方が提出する書類の構成や、書く内容の整理をお手伝いします'),
     ('入学後の学習','入学後の授業についていくための英語の準備や、日々の学習についてご相談いただけます')])+'</ul>'
     '<p class="muted">特定の学校の比較や推薦は行っておりません。選考の内容は各校が公表している募集要項をご確認ください</p>'),
   ('price','料金','税込です','<div class="ewrap rise"><table class="etbl stk"><thead><tr><th>プラン</th><th>料金（税込）</th><th>形式</th></tr></thead><tbody>'
     '<tr><th>インター受験相談</th><td data-l="料金（税込）">¥5,000 / 60分</td><td data-l="形式">オンライン（対面も可）</td></tr></tbody></table></div>'
     '<p class="muted">お子さまの面接練習やアプリケーションレターの添削は、<a href="/services/international-school-admissions/">インター受験対策</a>（60分¥15,000）で行います</p>')],
  faq=[('子どもが同席しなくても大丈夫ですか？','はい。保護者の方のみでご相談いただけます'),
       ('どの学校が良いか教えてもらえますか？','特定の学校の比較や推薦は行っておりません。各校が公表している情報をもとに、ご家庭で確認しておくとよい点を整理します'),
       ('オンラインで相談できますか？','はい。オンラインでご相談いただけます')],
  nxt=[('/services/international-school-admissions/','インター受験対策','英語面接の練習とアプリケーションレター'),('/services/consultation/','インター保護者の個別相談','学習・進路・就活')],
  cta=('インター受験相談のお申し込み','ご希望の日時とご相談内容をお送りください','プランを見て申し込む'),
  card=('保護者の方','インター受験相談','出願準備・面接・アプリケーションレター。60分¥5,000')),
]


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
            {'@type': 'ListItem', 'position': 3, 'name': p['crumb'], 'item': url}]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, indent=1) + '</script>', s, count=1, flags=re.S)
    c, t = p['color'], p['tint']
    toc = ''.join(f'<li><a href="#{sid}"><span>{k}</span>{h}</a></li>' for k, (sid, h, _, _) in enumerate(p['sections'], 1))
    body = ''
    for k, (sid, h, sub, inner) in enumerate(p['sections'], 1):
        sb = f'<p class="step-sub">{sub}</p>' if sub else ''
        body += f'<div class="step" id="{sid}"><span class="step-n">{k}</span><div><h3>{h}</h3>{sb}</div></div>{inner}'
        if sid == 'price':
            body += f'<p class="to-plan" style="margin-top:22px"><a class="btn btn-or" href="/#{p["plan"]}">プランを見て申し込む</a></p>'
    faq = ''.join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in p['faq'])
    nx = ''.join(f'<a href="{h}"{" class=\"main\"" if i == 0 else ""} style="--k:{c}">{"<span class=\"tg\">次に読む</span>" if i == 0 else ""}<b>{b}</b><span class="d">{d}</span><span class="go">詳しく見る →</span></a>'
                 for i, (h, b, d) in enumerate(p['nxt']))
    ch, cp, cb = p['cta']
    main = f'''<main>
<section class="phero" style="--c:{c};--ct:{t}">
  <div class="wrap">
    <div class="crumb"><a href="/">Camino</a><span>›</span><a href="/services/">サービス</a><span>›</span><span>{p['crumb']}</span></div>
    <div class="ph"><h1><small>サービス</small>{p['h1']}</h1></div>
    <p class="lead">{p['lead']}</p><nav class="otl" aria-label="目次"><p>目次</p><ol>{toc}</ol></nav>
  </div>
</section>
<section class="sec first th" style="--c:{c};--ct:{t}">
  <div class="wrap">
{body}
  </div>
</section>
<section class="sec" id="faq">
  <div class="wrap">
    <div class="sec-h c"><div class="eyebrow">FAQ</div><h2>よくある質問</h2></div>
    <div class="faq">{faq}</div>
  </div>
</section>
<section class="sec sec-alt" id="next">
  <div class="wrap">
    <div class="sec-h"><div class="eyebrow">Next</div><h2>あわせて読みたい</h2></div>
    <div class="nx rise">{nx}</div>
  </div>
</section>
<section class="sec" style="border-top:none;padding-top:10px"><div class="wrap"><div class="cta rise"><div><h2>{ch}</h2><p>{cp}</p></div><div class="cta-btns"><a class="btn btn-or" href="/#{p['plan']}">{cb}</a></div></div></div></section>'''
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
