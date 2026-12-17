# -*- coding: utf-8 -*-
"""All /services/<slug>/ pages, in one short format (Dec 2026).

Each page is built from _build/services/template.html (a saved copy of an old service
page: head, header, sub-nav and footer) with its own head tags, JSON-LD and <main>:
lead and buttons, 指導内容 with icons, optional 対応科目, and 対応エリア (route map,
cities and stations copied from the home page). No prices, TOC or FAQ: those live in
the plan section of the home page. Run from the repository root:
python3 _build/services/new_pages.py
"""
import json, os, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://caminotutor.com'
TEMPLATE = os.path.join(ROOT, '_build', 'services', 'template.html')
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
 'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.4 15.4 21 21"/>',
 'target': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 'brief': '<rect x="3" y="7.5" width="18" height="12.5" rx="2"/><path d="M9 7.5V5.5a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 5.5v2"/><path d="M3 12.5h18"/>',
 'lab': '<path d="M9.5 3h5M10.5 3v6L5 19a1.5 1.5 0 0 0 1.3 2h11.4A1.5 1.5 0 0 0 19 19l-5.5-10V3"/><path d="M7.5 15h9"/>',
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
  h1='英語指導・|英会話',
  desc='神戸・芦屋・西宮・大阪で、小学生から高校生までの英語指導・英会話を行う家庭教師。英語と日本語の両方を母語とするバイリンガル講師が、フォニックス・発音・スペリングから、学校の英語の授業や定期テスト、英会話まで、マンツーマンで指導します。日本の学校に通うお子さまも対象。英語以外の教科は扱っていません。オンライン対応',
  lead='神戸・芦屋・西宮・大阪で、小学生から高校生までの英語指導・英会話を行う家庭教師です。英語と日本語の両方を母語とするバイリンガル講師が、マンツーマンで指導します。日本の学校に通うお子さま、帰国子女やインター生など、英語を伸ばしたいお子さまが対象です。指導は英語のみで、英語以外の教科は扱っておりません',
  hero='chat', items=[('フォニックス','文字と音のつながり','aa'),('発音','口や舌の動かし方、アクセント、イントネーション','wave'),('スペリング・語彙','音とつづりの規則、使える語彙','pencil'),
         ('リーディング・ライティング','英語の本の読解、エッセイ・作文','book'),('学校の英語の授業・定期テスト','教科書に沿った学習と復習','clip'),('英会話・ディスカッション・プレゼンテーション','英語で考えを伝える練習','chat')],
  card=('小学生〜高校生','英語指導・英会話','フォニックス・発音から学校の英語授業まで。60分¥10,000〜')),
 dict(plan='plan-admissions', slug='international-school-admissions', color='#8a5a2b', tint='#f6efe7', crumb='インター受験対策', cta2=('お問い合わせ', '/#contact'),
  title='インター受験対策｜英語面接の練習・アプリケーションレター｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='インター受験対策',
  desc='神戸・芦屋・西宮・大阪で、インターナショナルスクールの受験対策を行う家庭教師。インターナショナルスクール出身のバイリンガル講師が、お子さまの英語面接の練習と、保護者の方が提出するアプリケーションレターの準備をサポートします。オンライン対応',
  lead='神戸・芦屋・西宮・大阪で、インターナショナルスクールの受験対策を行う家庭教師です。インターナショナルスクール出身のバイリンガル講師が、お子さまの英語面接の練習と、保護者の方が提出するアプリケーションレターの準備をサポートします',
  hero='school', items=[('英語面接の練習','自己紹介や好きなこと、学校生活についての受け答え','people'),('受け答えの英語','質問の聞き取りと、短く分かりやすい答え方','reply'),
         ('アプリケーションレター','構成と英語の表現','letter'),('入学に向けた英語の準備','現在の英語力の確認と、取り組む内容','steps')],
  card=('保護者・お子さま','インター受験対策','英語面接の練習とアプリケーションレター。60分¥15,000')),
 dict(plan='plan-ao', slug='ao-admissions', color='#8a5a2b', tint='#f6efe7', crumb='AO入試対策', cta2=('お問い合わせ', '/#contact'),
  title='AO入試（総合型選抜）対策｜志望理由書・面接・小論文・プレゼン｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='AO入試対策|（総合型選抜）',
  desc='神戸・芦屋・西宮・大阪で、大学のAO入試（総合型選抜）の対策を行う家庭教師。アドミッションポリシーを読み解いた志望理由書・学修計画書づくり、日本語・英語の模擬面接、小論文の書き方と添削、プレゼンテーションまで、マンツーマンでサポートします。帰国子女・日本の高校生が対象。オンラインにも対応',
  lead='神戸・芦屋・西宮・大阪で、大学のAO入試（総合型選抜）の対策を行う家庭教師です。帰国子女の方、日本の高校に通う方のどちらも対象です。外資系コンサルティングファームで身につけた、考えを論理的に組み立てて伝える方法をもとに、志望理由書・面接・小論文・プレゼンテーションをマンツーマンで指導します',
  hero='pencil',
  pre=('AO入試（総合型選抜）で評価されるもの',
       '総合型選抜は、詳細な書類審査と時間をかけた丁寧な面接などを組み合わせて、志願者の能力・適性や学ぶ意欲、目的意識を総合的に評価する入試です。出願書類に加えて、小論文・面接・プレゼンテーションなど、大学が行う評価方法を少なくとも一つ使うことになっています',
       [('出願書類', [('調査書', '高校が作成する、成績や活動の記録', False),
                       ('志望理由書', 'その大学・学部で学びたい理由（大学入学希望理由書）', True),
                       ('学修計画書', '入学後に何をどう学ぶかの計画', True),
                       ('活動報告書', '高校での活動と、その成果', False),
                       ('資格・検定試験の成績', '英検・TOEFLなどの成績', False)]),
        ('大学が行う選考', [('面接', '個人面接・グループ面接', True),
                            ('口頭試問', '志望分野の知識や考えを、口頭で問われる', True),
                            ('小論文・エッセイ', '試験当日に書くもの、事前に提出するもの', True),
                            ('プレゼンテーション', 'テーマについて発表し、質問に答える', True),
                            ('集団討論・ディベート', '複数の受験者で話し合う', False),
                            ('教科・科目のテスト', '大学独自のテストや、大学入学共通テスト', False),
                            ('実技', '芸術・体育などの分野', False)])],
       '出典：文部科学省「大学入学者選抜実施要項」をもとに作成。選考の内容は大学・学部によって異なります',
       'https://www.mext.go.jp/a_menu/koutou/senbatsu/1346785.htm'),
  sched=('AO入試（総合型選抜）のスケジュールと英語の基準',
         '総合型選抜の出願は9月1日以降、合格発表は11月1日以降と定められています（文部科学省「大学入学者選抜実施要項」）。英語の力を活かせる総合型選抜や公募制の推薦入試では、多くの大学で9月から出願が始まります。TOEFL iBTは2026年1月21日の受験分からスコアの表示が1〜6に変わったため、多くの大学が旧スコア（0〜120）と新スコアの両方で基準を示しています。「／」の左が旧スコア、右が新スコアです',
         [('関東・東北の私立大学', [
             ('慶應義塾大学','総合政策・環境情報学部 AO入試（夏秋AO）','9月上旬〜','最低点なし','https://www.keio.ac.jp/ja/admissions/faculty/examinations/ao-sfc-pem/'),
             ('早稲田大学','国際教養学部 AO入試 国内選考','9月上旬〜','最低点なし（スコアの提出は必須）','https://www.waseda.jp/fire/sils/applicants/data/'),
             ('国際基督教大学','総合型選抜','9月上旬〜','大学HPに開示なし','https://www.icu.ac.jp/admissions/undergraduate/exam/'),
             ('青山学院大学','文学部英米文学科 自己推薦','9月中旬〜','68点以上／3.5以上','https://www.aoyama.ac.jp/wp-content/uploads/2026/07/ad_2027_literature_english_20260709_Ka2F7.pdf'),
             ('立教大学','異文化コミュニケーション学部 自由選抜入試','9月中旬〜','大学HPに開示なし','https://www.rikkyo.ac.jp/admissions/faq/admissions2.html'),
             ('明治大学','国際日本学部 自己推薦','9月下旬〜','72点以上／4以上','https://www.meiji.ac.jp/exam/reference/6t5h7p00000burkr-att/tp9_youkou_27.pdf'),
             ('法政大学','グローバル教養学部 自己推薦（S基準／A基準）','9月上旬／10月上旬〜中旬','S基準 90点以上／A基準 最低点なし','https://www.hosei.ac.jp/gis/info/article-20260610185547/'),
             ('上智大学','総合グローバル学部 推薦入学試験（公募制）','11月上旬〜','大学HPに開示なし','https://adm.sophia.ac.jp/jpn/gakubu_tokubetsu_ad/koubo/')]),
          ('関西・九州の私立大学', [
             ('関西学院大学','探究評価型入試（文系学部）','9月上旬〜','42点以上（CEFR B1）または評定3.5以上','https://www.kwansei.ac.jp/admissions/assets/2027_inquiry_assessment_guidelines.pdf'),
             ('立命館大学','グローバル教養学部（10月選考／12月選考）','9月中旬〜／11月中旬〜','81点以上／4.0以上（技能別の基準あり）','https://admission.ritsumei.ac.jp/media/2026/03/26/2027overview.pdf'),
             ('同志社大学','グローバル・コミュニケーション学部 推薦選抜','11月上旬〜','大学HPに開示なし','https://www.doshisha.ac.jp/files/nyugk/page/00-ALL_2027.pdf'),
             ('立命館アジア太平洋大学','総合型選抜（第1回〜第4回）','9月上旬〜12月上旬','大学HPに開示なし','https://admissions.apu.ac.jp/admissions/how_to_apply/?lang=ja')]),
          ('国公立大学', [
             ('国際教養大学','総合選抜型入試 I','9月中旬〜','61点以上','https://admission.aiu.ac.jp/ug/comp_april/'),
             ('東北大学','AO入試 II期／III期（III期は共通テスト後）','10月下旬〜／1月中旬〜','最低点なし（英語資格は評価の対象）','https://admissions.tohoku.ac.jp/ja/adcms/wp-content/uploads/2025/12/r8ao2.pdf')])],
         '出願時期の出典：ベネッセ海外進学・留学ラボ「『得意な英語』を活かして国内グローバル大の総合型選抜（AO入試）を受験するには？」（2026年2月時点の情報）。TOEFL iBTの基準は各大学の募集要項・公式サイト（2026年12月確認）で、各基準のリンク先が出典です。「大学HPに開示なし」は、大学の公式サイトで数値の基準を確認できなかったものです。日程や基準は年度によって変わるため、必ず各大学の最新の募集要項でご確認ください',
         'https://www.benesse-glc.com/lab/blog/jyouhou230401'),
  items=[('志望理由書・学修計画書','アドミッションポリシー（大学が求める学生像）を読み、自分の経験・関心・将来の目標とのつながりを整理して、「なぜこの大学か」を論理的に組み立てて文章にします','letter'),
         ('面接・口頭試問','志望理由書をもとにした想定質問で模擬面接を行い、答えの組み立て方と話し方をフィードバック。志望分野の知識や考えを、自分の言葉で説明する練習も行います。英語面接にも対応','people'),
         ('小論文','主張と根拠を筋道立てて組み立てる書き方、書く前の構成メモ、志望校の出題形式に合わせた練習と添削・書き直し','pencil'),
         ('プレゼンテーション','伝えたいことを一つに絞った構成、スライドの作り方、時間内に話す練習と質疑応答','steps')]),
 dict(plan='plan-admissions-consult', slug='admissions-consultation', color='#0f6b70', tint='#e9f4f3', crumb='インター受験相談', h2='ご相談内容', cta2=('お問い合わせ', '/#contact'),
  title='インター受験相談｜保護者の方向け・出願準備と面接の相談｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='インター受験相談',
  desc='インターナショナルスクールへの入学を検討している保護者の方向けの個別相談。インターナショナルスクール出身の講師が、出願準備の進め方や面接・アプリケーションレターへの備え、入学後の英語学習についてご相談に応じます。神戸・芦屋・西宮・大阪・オンライン',
  lead='インターナショナルスクールへの入学を検討している保護者の方向けの個別相談です。インターナショナルスクール出身の講師が、神戸・芦屋・西宮・大阪での対面、またはオンラインでご相談に応じます',
  hero='reply', items=[('出願準備の進め方','スケジュールと、ご家庭で準備しておくこと','cal'),('面接への備え','お子さまの面接・保護者面接','people'),
         ('アプリケーションレター','書く内容の整理','letter'),('入学後の学習','英語と日々の学習の準備','book')],
  card=('保護者の方','インター受験相談','出願準備・面接・アプリケーションレター。60分¥5,000')),
 dict(plan='plan-tutor', slug='ib', color='#1d5bd8', tint='#eaf1fd', crumb='IB（国際バカロレア）の家庭教師',
  title='国際バカロレア（IB）の家庭教師｜DP・MYP・PYP、IA・EE・TOKまで｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='IB（国際バカロレア）|の家庭教師',
  desc='神戸・芦屋・西宮・大阪で、国際バカロレア（IB）のDP・MYP・PYPを指導する家庭教師。IBディプロマを取得したインター卒業生の講師が、各科目の授業の理解と試験対策、IA・EE・TOKの進め方まで、日英バイリンガルでサポートします。オンラインにも対応。初回60分無料',
  lead='神戸・芦屋・西宮・大阪で、国際バカロレア（IB）のDP・MYP・PYPを指導する家庭教師です。講師は、インターナショナルスクールでIBディプロマを取得したインター卒業生です。DPの各科目の授業と試験対策に加えて、IA・EE・TOKなど、IB特有の課題の進め方もサポートします。MYP・PYPの授業にも対応します',
  hero='globe', items=[('DPの各科目','授業内容の理解、過去問演習、評価規準にもとづく答案の見直し','book'),('IA（内部評価）','テーマ選び、研究課題の絞り込み、レポートの構成','search'),
         ('EE（課題論文）','研究課題の設定から、振り返り（RPPF）まで','pencil'),('TOK','エキシビションとエッセイの考え方','chat'),
         ('MYP','評価規準（A〜D）を意識した課題の仕上げ方、eAssessment対策','clip'),('PYP','英語での学習の土台づくり、探究の学習のサポート','school')],
  subjects=[('IB DP', [('/subjects/ib/mathematics-analysis-and-approaches/', 'IB 数学 AA', 'Mathematics: analysis and approaches'), ('/subjects/ib/mathematics-applications-and-interpretation/', 'IB 数学 AI', 'Mathematics: applications and interpretation'), ('/subjects/ib/physics/', 'IB 物理', 'Physics'), ('/subjects/ib/chemistry/', 'IB 化学', 'Chemistry'), ('/subjects/ib/biology/', 'IB 生物', 'Biology'), ('/subjects/ib/environmental-systems-and-societies/', 'IB 環境システムと社会', 'Environmental systems and societies'), ('/subjects/ib/computer-science/', 'IB コンピュータサイエンス', 'Computer science'), ('/subjects/ib/english-a-language-and-literature/', 'IB 英語A：言語と文学', 'English A: language and literature'), ('/subjects/ib/english-a-literature/', 'IB 英語A：文学', 'English A: literature'), ('/subjects/ib/japanese-a/', 'IB 日本語A（国語）', 'Japanese A: language and literature / literature'), ('/subjects/ib/english-b/', 'IB 英語B', 'English B'), ('/subjects/ib/japanese-b/', 'IB 日本語B', 'Japanese B'), ('/subjects/ib/economics/', 'IB 経済', 'Economics'), ('/subjects/ib/business-management/', 'IB ビジネス・マネジメント', 'Business management'), ('/subjects/ib/history/', 'IB 歴史', 'History'), ('/subjects/ib/geography/', 'IB 地理', 'Geography'), ('/subjects/ib/psychology/', 'IB 心理学', 'Psychology'), ('/subjects/ib/global-politics/', 'IB グローバル政治', 'Global politics')])], subj_h2='対応科目（IB DP）'),
 dict(plan='plan-tutor', slug='igcse-a-level', color='#1d5bd8', tint='#eaf1fd', crumb='IGCSE・A Levelの家庭教師',
  title='IGCSE・A Levelの家庭教師｜Cambridgeの全科目対策｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='IGCSE・A Level|（Cambridge）|の家庭教師',
  desc='神戸・芦屋・西宮・大阪で、Cambridge IGCSE・AS & A Levelを指導する家庭教師。インター卒業生の講師が、各科目の授業の理解、コースワーク、過去問（past papers）と採点基準（mark scheme）を使った試験対策まで、日英バイリンガルでサポートします。オンラインにも対応。初回60分無料',
  lead='神戸・芦屋・西宮・大阪で、Cambridge IGCSE・AS & A Levelを指導する家庭教師です。ブリティッシュ系のインターで学ぶIGCSE・A Levelの授業と試験対策を行います。Cambridgeの試験は、過去問（past papers）と採点基準（mark scheme）を使った練習が得点に直結するため、答案の書き方まで丁寧に見ていきます',
  hero='clip', items=[('授業の理解','学校で習った単元を、日本語と英語で解説','book'),('過去問演習','past papersを使い、mark schemeにもとづいて答案を見直します','clip'),
         ('CoreとExtended','IGCSEで受けるレベルと、目標の成績に合わせた対策','steps'),('コースワーク','英語・地理・歴史などの課題の進め方','pencil'),
         ('ASからA Levelへ','AS Levelの内容を2年目まで保つ復習計画','cal')],
  subjects=[('IGCSE', [('/subjects/igcse/mathematics-0580/', 'IGCSE 数学', 'Mathematics'), ('/subjects/igcse/additional-mathematics-0606/', 'IGCSE 上級数学', 'Additional Mathematics'), ('/subjects/igcse/physics-0625/', 'IGCSE 物理', 'Physics'), ('/subjects/igcse/chemistry-0620/', 'IGCSE 化学', 'Chemistry'), ('/subjects/igcse/biology-0610/', 'IGCSE 生物', 'Biology'), ('/subjects/igcse/co-ordinated-sciences-0654/', 'IGCSE 理科（ダブル・アワード）', 'Co-ordinated Sciences (Double Award)'), ('/subjects/igcse/combined-science-0653/', 'IGCSE 理科（シングル・アワード）', 'Combined Science'), ('/subjects/igcse/first-language-english-0500/', 'IGCSE 英語（第一言語）', 'First Language English'), ('/subjects/igcse/literature-in-english-0475/', 'IGCSE 英文学', 'Literature in English'), ('/subjects/igcse/economics-0455/', 'IGCSE 経済', 'Economics'), ('/subjects/igcse/business-0264/', 'IGCSE ビジネス', 'Business'), ('/subjects/igcse/computer-science-0478/', 'IGCSE コンピュータサイエンス', 'Computer Science'), ('/subjects/igcse/geography-0460/', 'IGCSE 地理', 'Geography'), ('/subjects/igcse/history-0470/', 'IGCSE 歴史', 'History')]), ('A Level', [('/subjects/a-level/mathematics-9709/', 'A Level 数学', 'Mathematics'), ('/subjects/a-level/further-mathematics-9231/', 'A Level 上級数学', 'Further Mathematics'), ('/subjects/a-level/physics-9702/', 'A Level 物理', 'Physics'), ('/subjects/a-level/chemistry-9701/', 'A Level 化学', 'Chemistry'), ('/subjects/a-level/biology-9700/', 'A Level 生物', 'Biology'), ('/subjects/a-level/economics-9708/', 'A Level 経済', 'Economics'), ('/subjects/a-level/business-9609/', 'A Level ビジネス', 'Business'), ('/subjects/a-level/computer-science-9618/', 'A Level コンピュータサイエンス', 'Computer Science'), ('/subjects/a-level/english-language-9093/', 'A Level 英語（言語）', 'English Language'), ('/subjects/a-level/literature-in-english-9695/', 'A Level 英文学', 'Literature in English'), ('/subjects/a-level/psychology-9990/', 'A Level 心理学', 'Psychology'), ('/subjects/a-level/geography-9696/', 'A Level 地理', 'Geography'), ('/subjects/a-level/history-9489/', 'A Level 歴史', 'History')])], subj_h2='対応科目'),
 dict(plan='plan-tutor', slug='ap', color='#1d5bd8', tint='#eaf1fd', crumb='APの家庭教師',
  title='APの家庭教師｜AP各科目の授業と5月の試験対策｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='AP（アドバンスト・|プレースメント）|の家庭教師',
  desc='神戸・芦屋・西宮・大阪で、AP（アドバンスト・プレースメント）を指導する家庭教師。インター卒業生の講師が、AP各科目の授業の理解から、5月の試験に向けた過去の記述問題（free-response questions）の演習まで、日英バイリンガルでサポートします。オンラインにも対応。初回60分無料',
  lead='神戸・芦屋・西宮・大阪で、AP（アドバンスト・プレースメント）を指導する家庭教師です。アメリカン系のインターで学ぶAPの授業と、毎年5月の試験の対策を行います。APの試験は選択問題と記述問題で構成され、記述ではCollege Boardの採点基準にそった答え方が求められます',
  hero='steps', items=[('授業の理解','大学1年生レベルの内容を、日本語と英語で解説','book'),('記述問題の対策','College Boardが公開している過去の free-response questions と採点基準を使った練習','clip'),
         ('エッセイ','English Language・Literature、History のエッセイ（DBQ・LEQ）の構成','pencil'),('学習計画','5月の試験から逆算した、科目ごとの計画づくり','cal'),
         ('大学進学','スコアの使われ方と、送るスコアの考え方','school')],
  subjects=[('AP', [('/subjects/ap/calculus-ab/', 'AP 微積分AB', 'Calculus AB'), ('/subjects/ap/calculus-bc/', 'AP 微積分BC', 'Calculus BC'), ('/subjects/ap/precalculus/', 'AP プレカルキュラス', 'Precalculus'), ('/subjects/ap/statistics/', 'AP 統計', 'Statistics'), ('/subjects/ap/physics-1/', 'AP 物理1', 'Physics 1: Algebra-Based'), ('/subjects/ap/physics-c-mechanics/', 'AP 物理C：力学', 'Physics C: Mechanics'), ('/subjects/ap/chemistry/', 'AP 化学', 'Chemistry'), ('/subjects/ap/biology/', 'AP 生物', 'Biology'), ('/subjects/ap/environmental-science/', 'AP 環境科学', 'Environmental Science'), ('/subjects/ap/computer-science-a/', 'AP コンピュータサイエンスA', 'Computer Science A'), ('/subjects/ap/english-language/', 'AP 英語（言語と作文）', 'English Language and Composition'), ('/subjects/ap/english-literature/', 'AP 英文学', 'English Literature and Composition'), ('/subjects/ap/us-history/', 'AP アメリカ史', 'United States History'), ('/subjects/ap/world-history/', 'AP 世界史：近現代', 'World History: Modern'), ('/subjects/ap/macroeconomics/', 'AP マクロ経済', 'Macroeconomics'), ('/subjects/ap/microeconomics/', 'AP ミクロ経済', 'Microeconomics'), ('/subjects/ap/psychology/', 'AP 心理学', 'Psychology'), ('/subjects/ap/japanese/', 'AP 日本語と日本文化', 'Japanese Language and Culture')])], subj_h2='対応科目'),
 dict(plan='plan-test', slug='english-tests', color='#1d5bd8', tint='#eaf1fd', crumb='英語資格試験の対策',
  title='英検・TOEFL・IELTS・TOEIC対策の個別指導｜大人も受講可｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='英検・TOEFL・|IELTS・TOEIC対策',
  desc='神戸・芦屋・西宮・大阪で、英検・TOEFL iBT・IELTS・TOEICの個別対策。各試験の出題形式と評価基準をふまえて、現在の得点と技能別の課題を分析し、目標スコアに向けて重点的に指導します。インター生・帰国子女のほか、大人の方も受講いただけます。オンライン対応。初回60分無料',
  lead='神戸・芦屋・西宮・大阪で、英検・TOEFL・IELTS・TOEICの個別対策を行います。目標スコアや現在の英語力に応じて、各試験の出題形式や評価基準をふまえ、現在の得点と技能別の課題を分析し、優先的に取り組むべき分野を明確にして指導します。お子さんだけでなく、大人の方も受講いただけます',
  hero='target', items=[('現状の分析','直近のスコアや模試から、技能別の課題を整理','search'),('重点指導','目標に対して伸ばしやすい分野から優先的に練習','target'),
         ('ライティング・スピーキング','実際の解答や発話をもとに、評価基準にそって具体的にフィードバック','chat'),('学習方法の提案','独学では気づきにくい弱点と、効果的な勉強法','steps')],
  subjects=[('', [('/column/english/eiken/', '英検', '8つの級・CSEスコア・試験日程'), ('/column/english/toefl/', 'TOEFL iBT', '2026年からの新形式・1〜6のスコア'), ('/column/english/ielts/', 'IELTS', 'AcademicとGeneral Training・バンドスコア'), ('/column/english/toeic/', 'TOEIC L&R', '構成・スコア・公開テスト日程')])], subj_h2='対応する試験'),
 dict(plan='plan-ib', slug='consultation', color='#0f6b70', tint='#e9f4f3', crumb='インター保護者の個別相談', h2='ご相談内容',
  title='インター保護者の個別相談｜学習・カリキュラム・大学進学・就活｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='インター保護者の|個別相談',
  desc='インターナショナルスクールに通うお子さんの保護者の方のための個別相談。日々の学習やカリキュラム・科目選択、国内外の大学進学、就職活動まで、インター卒業生の講師が疑問を整理し、今後の方針を一緒に考えます。神戸・芦屋・西宮・大阪・オンライン。15分の無料電話相談あり',
  lead='インターナショナルスクールでの学習・カリキュラム・進路選択について、保護者の方が抱える疑問や課題を整理し、今後の方針や具体的な対応策を一緒に検討します。まずは15分の無料電話相談からご利用いただけます',
  hero='people', cta2=('無料電話相談', '/#contact'),
  items=[('日々の学習・カリキュラム','宿題や課題への家庭での取り組み方、学習習慣の定着、IB・Cambridge・APの履修科目の選び方','book'),
         ('大学進学・受験','志望大学・学部の選び方と出願の流れ、IB・A Levelの成績が評価されるしくみ、学年ごとの準備とスケジュール','school'),
         ('就職活動・キャリア','国内外の就職活動の進め方、英語面接・エントリーシートの準備、業界・企業選び','brief')]),
 dict(plan='plan-pc', slug='parent-conference', color='#0f6b70', tint='#e9f4f3', crumb='ペアレント・カンファレンス', h2='サポート内容',
  title='インターの保護者面談に同席・代理出席｜ペアレント・カンファレンス｜神戸・芦屋・西宮・大阪・オンライン｜Camino',
  h1='保護者面談の|同席・代理出席|（ペアレント・|カンファレンス）',
  desc='インターナショナルスクールの保護者面談（ペアレント・カンファレンス）への同席・代理出席。英語での先生とのやりとりをはじめ、授業の進捗や学習状況、学校生活の確認まで、ご家庭のご要望に応じて対応し、内容を報告書にまとめて共有します。神戸・芦屋・西宮・大阪・オンライン',
  lead='インターナショナルスクールの保護者面談において、学校とご家庭との円滑なコミュニケーションをサポートします。英語での先生とのやりとりをはじめ、授業の進捗や学習状況、学校生活に関する確認など、ご家庭のご要望に応じて対応します',
  hero='school', cta2=('お問い合わせ', '/#contact'),
  items=[('事前の打ち合わせ','面談で確認したいことを、ご家庭と事前に整理します','clip'),('面談への同席・代理出席','英語での先生とのやりとりをサポートします','people'),
         ('報告書','話し合った内容、確認事項、今後の対応方針を報告書にまとめて共有します','letter')]),
]

NAV_GROUPS = [
 ('インター生', [('IB', 'ib'), ('IGCSE・A Level', 'igcse-a-level'), ('AP', 'ap'), ('英語資格', 'english-tests')]),
 ('帰国子女・日本の一般校生', [('英語指導・英会話', 'english'), ('インター受験対策', 'international-school-admissions'), ('AO入試対策', 'ao-admissions'), ('英語資格', 'english-tests')]),
 ('保護者の方', [('保護者の相談', 'consultation'), ('インター受験相談', 'admissions-consultation'), ('面談の同席', 'parent-conference')]),
]


def subnav(cur):
    """Two-row service nav: audiences on top, that audience's plans below.

    Tapping an audience switches the lower row without leaving the page; without
    JavaScript it links to the audience's first page.
    """
    gi = next(n for n, (_, links) in enumerate(NAV_GROUPS) if any(sl == cur for _, sl in links))
    top, rows = ['<span class="gl">対象</span>'], []
    for n, (label, links) in enumerate(NAV_GROUPS):
        on = ' class="on" aria-current="true"' if n == gi else ''
        top.append(f'<a href="/services/{links[0][1]}/" data-g="{n}"{on}>{label}</a>')
        items = ''.join(f'<a href="/services/{sl}/"' + (' class="on" aria-current="page"' if sl == cur else '') + f'>{name}</a>'
                        for name, sl in links)
        rows.append(f'<div class="toc-in gn-p" data-g="{n}"' + ('' if n == gi else ' hidden') + f'><span class="gl">サービス</span>{items}</div>')
    js = ('<script>document.querySelectorAll(".gnav .gn-a a").forEach(function(a){a.addEventListener("click",function(e){'
          'e.preventDefault();var g=a.dataset.g;document.querySelectorAll(".gnav .gn-a a").forEach(function(b){'
          'var on=b===a;b.classList.toggle("on",on);if(on)b.setAttribute("aria-current","true");else b.removeAttribute("aria-current")});'
          'document.querySelectorAll(".gnav .gn-p").forEach(function(r){r.hidden=r.dataset.g!==g})})})</script>')
    return ('<nav class="toc gnav" aria-label="サービス"><div class="toc-in gn-a">' + ''.join(top) + '</div>'
            + ''.join(rows) + '</nav>' + js)


ENT_CSS = ('<style>'
  '.gnav .gn-a{padding-bottom:4px}'
  '.gnav .gl{min-width:5.2em;letter-spacing:.08em;text-transform:none;font-family:inherit;font-size:11.5px}'
  '@media(max-width:640px){.gnav .toc-in{padding-left:10px;padding-right:10px;gap:2px}.gnav .gl{min-width:4.6em;font-size:11px;padding-right:2px;position:sticky;left:-10px;z-index:1;background:#faf8f4;align-self:stretch;display:flex;align-items:center}.gnav .gn-a a{font-size:12.5px;padding:5px 8px}.gnav .gn-p a{padding:5px 9px}}'
  '.gnav .gn-a a{font-size:14px;font-weight:600;color:var(--navy,#0b1f4b)}'
  '.gnav .gn-p{padding-top:4px;border-top:1px solid var(--line,#e3e8f1)}'
  '.gnav .gn-p[hidden]{display:none}'
  '.gnav .gn-p a{font-size:13px}'
  '.phero{position:relative;overflow:hidden}'
  '.ent-mark{position:absolute;right:max(60px,calc((100vw - 1180px)/2 + 76px));top:50%;transform:translateY(-50%);width:128px;height:128px;color:var(--c);opacity:.55;stroke-width:1.1}'
  '.ent-mark-c{position:absolute;right:max(20px,calc((100vw - 1180px)/2 + 30px));top:50%;transform:translateY(-50%);width:220px;height:220px;border-radius:50%;background:var(--ct);border:1px solid color-mix(in srgb,var(--c) 22%,transparent)}'
  '.phero .lead{max-width:min(760px,calc(100% - 280px))}'
  '.phero .wrap{position:relative;z-index:1}'
  '.phero h1 .nb{display:inline-block}'
  '@media(max-width:640px){.phero h1{font-size:min(30px,7.6vw)}}'
  '.ent>*{max-width:860px}'
  '.ent h2{display:flex;align-items:center;gap:14px;margin:4px 0 0;font-size:19px;font-weight:600}'
  '.ent h2::before{content:"";width:28px;height:2px;background:var(--c)}'
  '.ent-p{margin:18px 0 0;font-size:15.5px;line-height:2;color:var(--ink,#27344f)}'
  '.ent-ev{list-style:none;margin:10px 0 0;padding:0;max-width:none!important}'
  '.ent-ev li{display:grid;grid-template-columns:200px minmax(0,1fr) auto;column-gap:24px;align-items:center;padding:13px 0;border-bottom:1px solid var(--rule,#d8e0ee);color:var(--soft,#5c6984)}'
  '.ent-ev li b{font-weight:600;font-size:15px}'
  '.ent-ev li .d{font-size:14px;line-height:1.7}'
  '.ent-ev li.on{color:var(--navy,#0b1f4b)}.ent-ev li.on b{color:var(--c)}'
  '.ent-ok{font-size:12.5px;font-weight:600;color:var(--c);background:var(--ct);border-radius:999px;padding:4px 12px;white-space:nowrap}'
  '.ent-sc{list-style:none;margin:10px 0 0;padding:0;max-width:none!important}'
  '.ent-sc li{display:grid;grid-template-columns:150px minmax(0,1fr) 150px 220px;column-gap:24px;align-items:center;padding:12px 0;border-bottom:1px solid var(--rule,#d8e0ee);color:var(--navy,#0b1f4b)}'
  '.ent-sc li b{font-weight:600;font-size:15px}.ent-sc li .d{font-size:14px;line-height:1.7;color:var(--soft,#5c6984)}'
  '.ent-sc li .t{font-size:14px;font-weight:600;color:var(--c);text-align:right;font-variant-numeric:tabular-nums}'
  '.ent-sc li .e{font-size:13.5px;line-height:1.6;color:var(--navy,#0b1f4b);text-decoration:none;border-bottom:1px dotted var(--rule,#b9c7de);justify-self:start}'
  '.ent-sc li .e small{display:none}.ent-sc li .e.na{color:var(--soft,#5c6984);border-bottom:0}.ent-sc li .e:hover{color:var(--c)}'
  '.ent-sc li.hd{padding:0 0 8px;font-size:12px;color:var(--soft,#5c6984);border-bottom:1px solid var(--navy,#0b1f4b)}'
  '.ent-sc li.hd span:nth-child(3){text-align:right}'
  '@media(max-width:900px){.ent-sc li{grid-template-columns:minmax(0,1fr) auto;row-gap:3px}.ent-sc li .d{grid-column:1/-1;grid-row:2}.ent-sc li .e{grid-column:1/-1;grid-row:3}.ent-sc li .e small{display:inline;margin-right:8px;color:var(--soft,#5c6984)}.ent-sc li.hd{display:none}}'
  '.ent-src{margin:14px 0 0;font-size:12.5px;line-height:1.7}.ent-src a{color:var(--soft,#5c6984)}'
  '@media(max-width:640px){.ent-ev li{grid-template-columns:minmax(0,1fr) auto;row-gap:2px}.ent-ev li .d{grid-column:1/-1;grid-row:2}}'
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
  '.ent-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}'
  '.ent-cta .btn svg{transition:transform .2s}.ent-cta .btn:hover svg{transform:translateX(4px)}'
  '.ent-cta .btn-sub{background:#fff;color:var(--navy,#0b1f4b);border:1.5px solid color-mix(in srgb,var(--c) 45%,transparent)}'
  '.ent-subj{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:32px;max-width:none!important}'
  '.ent-subj li{border-bottom:1px solid var(--rule,#d8e0ee)}'
  '.ent-subj a{display:block;padding:13px 0;text-decoration:none;color:var(--navy,#0b1f4b)}'
  '.ent-subj b{display:block;font-weight:600;font-size:15px;line-height:1.5}'
  '.ent-subj small{display:block;font-size:12.5px;line-height:1.6;color:var(--soft,#5c6984)}'
  '.ent-subj a:hover b{color:var(--c)}'
  '.ent h3.ent-sh{font-family:var(--mincho,serif);font-size:18px;font-weight:600;color:#0b1f4b;margin:30px 0 0}'
  '.ent h2.ent-h2s{margin-top:64px}'
  '@media(max-width:900px){.ent-mark,.ent-mark-c{display:none}.phero .lead{max-width:none}.ent-areabox{grid-template-columns:1fr}.sl,.area-cities{grid-template-columns:1fr}.ent-where{border-right:0;border-bottom:1px solid #dbe5f4;padding:10px 24px}}@media(max-width:640px){.amap .am-lb{display:none}.amap .am-city{font-size:38px;opacity:.9}.amap .am-city.am-mt{display:none}.amap .am-bay{font-size:34px}.amap .am-line{stroke-width:9}.amap circle.am-st{display:none}.am-key{position:static;border:0;border-top:1px solid #dbe5f4;border-radius:0;justify-content:center;padding:10px}.ent-areabox{border-radius:16px}.sl-col{padding:20px 18px 6px}.ent-where .d{font-size:18px}.ent-cta .btn{flex:1 1 100%}}@media(max-width:900px){.ent-subj{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:760px){.ent-list{grid-template-columns:1fr}}@media(max-width:520px){.ent-subj{grid-template-columns:1fr}}'
  '@media(prefers-reduced-motion:reduce){.ent-ic,.ent-cta .btn svg{transition:none}}'
  '</style>')

def pre_html(p):
    """Optional section before 指導内容: what the exam evaluates, with Camino's part marked."""
    if not p.get('pre'):
        return ''
    h2, text, groups, src, url = p['pre']
    out = f'<h2>{h2}</h2><p class="ent-p">{text}</p>'
    for g, rows in groups:
        out += f'<h3 class="ent-sh">{g}</h3><ul class="ent-ev">'
        for name, d, ok in rows:
            tag = '<span class="ent-ok">Caminoで対策</span>' if ok else ''
            out += f'<li{" class=\"on\"" if ok else ""}><b>{name}</b><span class="d">{d}</span>{tag}</li>'
        out += '</ul>'
    out += f'<p class="ent-src"><a href="{url}" target="_blank" rel="noopener">{src}</a></p>'
    return out


def sched_html(p):
    """Optional schedule section: application periods by university."""
    if not p.get('sched'):
        return ''
    h2, text, groups, src, url = p['sched']
    out = f'<h2 class="ent-h2s">{h2}</h2><p class="ent-p">{text}</p>'
    for g, rows in groups:
        out += f'<h3 class="ent-sh">{g}</h3><ul class="ent-sc">'
        out += '<li class="hd" aria-hidden="true"><span>大学</span><span>入試</span><span>出願時期</span><span>TOEFL iBT の基準</span></li>' if g == groups[0][0] else ''
        out += ''.join(f'<li><b>{u}</b><span class="d">{n}</span><span class="t">{t}</span>'
                       + (f'<span class="e na"><small>TOEFL iBT</small>{e}</span></li>' if '開示なし' in e else
                          f'<a class="e" href="{eu}" target="_blank" rel="noopener"><small>TOEFL iBT</small>{e}</a></li>')
                       for u, n, t, e, eu in rows)
        out += '</ul>'
    out += f'<p class="ent-src"><a href="{url}" target="_blank" rel="noopener">{src}</a></p>'
    return out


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
    s = re.sub(r'<nav class="toc gnav" aria-label="サービス">.*?</nav>', lambda m: subnav(p['slug']), s, count=1, flags=re.S)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', 'name': p['h1'].replace('|', ''), 'description': p['desc'], 'inLanguage': 'ja', 'url': url,
         'isPartOf': {'@id': f'{SITE}/#website'}, 'dateModified': TODAY},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Camino', 'item': f'{SITE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': p['crumb'], 'item': url}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, indent=1) + '</script>', s, count=1, flags=re.S)
    c, t = p['color'], p['tint']
    items = ''.join(f'<li><span class="ent-ic">{svg(k)}</span><b>{x}</b><span class="d">{y}</span></li>' for x, y, k in p['items'])
    subj = ''
    if p.get('subjects'):
        groups = p['subjects']
        subj = f'<h2 class="ent-h2s">{p["subj_h2"]}</h2>'
        for head, rows in groups:
            if len(groups) > 1: subj += f'<h3 class="ent-sh">{head}</h3>'
            subj += '<ul class="ent-subj">' + ''.join(f'<li><a href="{u}"><b>{a}</b><small>{b}</small></a></li>' for u, a, b in rows) + '</ul>'
    l2, h2ref = p.get('cta2', ('無料体験レッスン', '/#contact'))
    cta = (f'<div class="ent-cta"><a class="btn btn-or" href="/#{p["plan"]}">料金・プランを見る{svg("arrow", 18)}</a>'
           f'<a class="btn btn-sub" href="{h2ref}">{l2}</a></div>')
    main = f"""<main>
{ENT_CSS}
<section class="phero" style="--c:{c};--ct:{t}">
  <span class="ent-mark-c" aria-hidden="true"></span>{svg(p['hero'], 230, 'ent-mark')}
  <div class="wrap">
    <div class="crumb"><a href="/">Camino</a><span>›</span><span>{p['crumb']}</span></div>
    <div class="ph"><h1><small>サービス</small>{''.join(f'<span class="nb">{x}</span>' for x in p['h1'].split('|'))}</h1></div>
    <p class="lead">{p['lead']}</p>
    {cta}
  </div>
</section>
<section class="sec first" style="--c:{c};--ct:{t}">
  <div class="wrap ent">
    {pre_html(p)}
    {sched_html(p)}
    <h2{' class="ent-h2s"' if p.get('pre') else ''}>{p.get('h2', '指導内容')}</h2>
    <ul class="ent-list">{items}</ul>
    {subj}
    <h2 class="ent-h2a">対応エリア</h2>
    {AREA}
    {_stations()}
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
        if f'<loc>{url}</loc>' in s:
            s = re.sub(r'(<loc>' + re.escape(url) + r'</loc>\s*<lastmod>)[^<]*', lambda m: m.group(1) + TODAY, s)
            continue
        entry = f'''  <url>
    <loc>{url}</loc>
    <lastmod>{TODAY}</lastmod>
    <xhtml:link rel="alternate" hreflang="ja" href="{url}"/>
  </url>
'''
        s = s.replace('</urlset>', entry + '</urlset>')
    open(p, 'w', encoding='utf-8').write(s)


for pg in PAGES:
    build(pg)
sitemap()
print('built', len(PAGES), 'service pages')
