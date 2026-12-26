"""Abdulrahman Wali portfolio — V2 static site generator.
Edit the text below, then run:  python build.py
Contact email is NOT stored in this file. Set it before building:
    Windows (PowerShell):  $env:PORTFOLIO_EMAIL = "you@example.com"; python build.py
    macOS/Linux:           PORTFOLIO_EMAIL="you@example.com" python build.py
Outputs plain HTML into ../site (no frameworks, no backend)."""
from pathlib import Path
from html import escape as e
import json, os

SITE = Path(__file__).resolve().parent.parent / 'site'
SITE_URL = 'https://abdulrahman-wali.pages.dev'   # change after choosing the Cloudflare Pages project name
EMAIL = os.environ.get('PORTFOLIO_EMAIL', '').strip()
LINKEDIN = 'https://www.linkedin.com/in/abdulrahman-wali-aa0813290/'
YEAR = 2026

# ---------------------------------------------------------------- strings
T = {
 'en': dict(
  name='Abdulrahman Wali', role='Data & business analytics · Makkah, Saudi Arabia',
  title='Data & Business Analytics', skip='Skip to content',
  nav=[('work', 'Work'), ('services', 'Services'), ('experience', 'Experience'), ('contact', 'Contact')],
  menu='Menu', theme='Switch light or dark theme', other='العربية', other_lang='ar',
  claim='Reliable data first. Clear decisions after.',
  lead='I clean, structure and analyse operational data, then turn it into Power BI dashboards, KPIs and recommendations that managers can act on. My background is the nonprofit sector, where I work with 20,000+ stakeholder records.',
  cta1='See case studies', cta2='Contact me',
  v_title='Try a data-quality check', v_sample='Illustrative sample',
  v_cols=('Record', 'City', 'Amount', 'Check'),
  v_note='Sample values written for this demo. No real or organisational data.',
  v=dict(run='Run checks', reset='Reset sample', idle='5 records waiting for review.', working='Checking records…',
         pending='Pending', valid='Valid', fixed='Standardized', flag='Needs review', dup='Duplicate',
         summary='5 checked: 2 standardized, 1 valid, 1 duplicate removed, 1 missing amount flagged — not guessed.'),
  rows=[('R-101', ' jeddah', 'Jeddah', '1,200', None, 'fixed'),
        ('R-102', 'Jedda', 'Jeddah', '950', None, 'fixed'),
        ('R-103', 'Makkah', None, '—', '!', 'flag'),
        ('R-104', 'Makkah', None, '1,450', None, 'valid'),
        ('R-104', 'Makkah', None, '1,450', None, 'dup')],
  work_h='Case studies', work_p='Each project starts from a business question and shows how the data was checked before any result was reported.',
  read='Read the case study',
  svc_h='How I can help', svc_p='Focused services for teams that need dependable numbers. Every engagement uses only the data you provide.',
  svc_inc='You receive', svc_note='Available for full-time roles and selected freelance projects. I do not publish client files without written permission.',
  exp_h='Experience', exp_p='Professional work, initiatives and education.',
  skills_h='Skills', certs_h='Certificates', edu_h='Education', courses='Training courses (14)', pending='In preparation',
  contact_h='Let’s talk about your data.', contact_p='Open to data, BI and business analysis roles in Saudi Arabia, and to freelance Power BI and data-quality projects.',
  email_missing='Email address to be added before publishing', linkedin='LinkedIn profile', footer='Built as a plain static site. No tracking.',
  back='All case studies', next='Next case study', facts=('Role', 'Context', 'Year', 'Tools'),
  notfound_h='This page does not exist.', notfound_p='The link may be outdated. Go back to the case studies.'),
 'ar': dict(
  name='عبدالرحمن ولي', role='إدارة وتحليل البيانات والأعمال · مكة المكرمة',
  title='إدارة وتحليل البيانات والأعمال', skip='انتقل إلى المحتوى',
  nav=[('work', 'المشاريع'), ('services', 'الخدمات'), ('experience', 'الخبرة'), ('contact', 'التواصل')],
  menu='القائمة', theme='تبديل الوضع الفاتح أو الداكن', other='English', other_lang='en',
  claim='بيانات موثوقة أولًا، ثم قرارات واضحة.',
  lead='أنظف البيانات التشغيلية وأنظمها وأحللها، ثم أحولها إلى لوحات Power BI ومؤشرات أداء وتوصيات يستطيع المديرون العمل بها. أعمل في القطاع غير الربحي مع أكثر من 20,000 سجل لأصحاب المصلحة.',
  cta1='استعرض دراسات الحالة', cta2='تواصل معي',
  v_title='جرّب فحص جودة البيانات', v_sample='عينة توضيحية',
  v_cols=('السجل', 'المدينة', 'المبلغ', 'الفحص'),
  v_note='قيم مكتوبة لهذا العرض فقط، ولا تتضمن أي بيانات حقيقية أو تخص جهة.',
  v=dict(run='شغّل الفحص', reset='إعادة العينة', idle='5 سجلات بانتظار المراجعة.', working='جارٍ فحص السجلات…',
         pending='بانتظار', valid='سليم', fixed='موحَّد', flag='للمراجعة', dup='مكرر',
         summary='فُحص 5 سجلات: توحيد 2، وسليم 1، وحذف مكرر 1، ورصد مبلغ ناقص للمراجعة دون تخمينه.'),
  rows=[('R-101', ' جده', 'جدة', '1,200', None, 'fixed'),
        ('R-102', 'جدّه ', 'جدة', '950', None, 'fixed'),
        ('R-103', 'مكة المكرمة', None, '—', '!', 'flag'),
        ('R-104', 'مكة المكرمة', None, '1,450', None, 'valid'),
        ('R-104', 'مكة المكرمة', None, '1,450', None, 'dup')],
  work_h='دراسات الحالة', work_p='يبدأ كل مشروع بسؤال أعمال، ويوضح كيف تحققت من البيانات قبل عرض أي نتيجة.',
  read='اقرأ دراسة الحالة',
  svc_h='كيف أساعدك', svc_p='خدمات مركزة للفرق التي تحتاج أرقامًا يُعتمد عليها، باستخدام البيانات التي تقدمها فقط.',
  svc_inc='ما تستلمه', svc_note='متاح للوظائف بدوام كامل ولمشاريع عمل حر مختارة. لا أنشر ملفات العملاء دون إذن مكتوب.',
  exp_h='الخبرة', exp_p='العمل المهني والمبادرات والتعليم.',
  skills_h='المهارات', certs_h='الشهادات', edu_h='التعليم', courses='الدورات التدريبية (14)', pending='قيد الإعداد',
  contact_h='لنتحدث عن بياناتك.', contact_p='مهتم بوظائف البيانات وذكاء الأعمال وتحليل الأعمال في المملكة، وبمشاريع Power BI وجودة البيانات في العمل الحر.',
  email_missing='يُضاف البريد الإلكتروني قبل النشر', linkedin='الملف على LinkedIn', footer='موقع ثابت بسيط، دون أدوات تتبع.',
  back='جميع دراسات الحالة', next='دراسة الحالة التالية', facts=('الدور', 'السياق', 'السنة', 'الأدوات'),
  notfound_h='هذه الصفحة غير موجودة.', notfound_p='قد يكون الرابط قديمًا. عد إلى دراسات الحالة.'),
}

# ---------------------------------------------------------------- projects
P = [
 dict(slug='tarabut', tools=['Python', 'Streamlit', 'Scenario analysis', 'Testing'],
  en=dict(kind='Hackathon prototype · team leader', title='TARABUT — decision support for nonprofit funding',
   short='An Arabic prototype that helps nonprofit teams see how a funding choice affects whether beneficiaries can complete a full service pathway.',
   facts=('Team leader, Team RAQI', 'Nonprofit Sector Data Analytics Hackathon, 2nd edition — organised by Kafaat Civil Association', '2026', 'Python, Streamlit'),
   sections=[
    ('The question', '<p>The usual question is “which programme deserves funding?”. TARABUT asks a different one: some empowerment pathways are a chain of linked stages, and one under-funded stage can stop beneficiaries from finishing the whole pathway. How can a team see that before the money is spent?</p>'),
    ('My role', '<p>I led Team RAQI through the hackathon: framing the problem, organising the evidence work and coordinating the build of the prototype. The project was nominated for the second stage and is under evaluation for the final stage.</p>'),
    ('Approach', '<ol class="steps"><li><span><b>Find the stage that limits the pathway</b>The analytical model highlights the stage that caps how many beneficiaries can complete the full pathway.</span></li><li><span><b>Compare options before spending</b>Funding alternatives are compared under the same budget ceiling, with results that can be reproduced.</span></li><li><span><b>Keep evidence and assumptions apart</b>Published evidence, simulation assumptions and AI suggestions are shown separately so a person reviews each one.</span></li></ol>'),
    ('The prototype', '<figure><div class="duo"><div class="frame"><img src="{root}assets/img/tarabut-desktop.webp" width="1140" height="335" loading="lazy" alt="TARABUT desktop interface header with tabs for the simulation lab, evidence, service pathways, AI review, import and methodology"></div><div class="frame"><img src="{root}assets/img/tarabut-mobile.webp" width="390" height="350" loading="lazy" alt="The same TARABUT interface on a mobile screen"></div></div><figcaption>The Arabic interface on desktop and mobile. The interface itself labels its simulation numbers as hypothetical.</figcaption></figure>'),
    ('Validation and limits', '<div class="kpis"><div><strong>64</strong><span>Python tests passed, 0 failed</span></div><div><strong>9</strong><span>browser interface checks passed</span></div><div><strong>24</strong><span>published programme and service descriptions</span></div><div><strong>5</strong><span>Saudi nonprofit organisations as sources</span></div></div><div class="callout"><p>TARABUT is a prototype. Its scenario results come from a declared simulation, including 500 hypothetical disruption scenarios; they are not measured social impact and do not recommend funding any real organisation. The methodology, code and detailed results stay confidential.</p></div>'),
   ],
   rights='© 2026 Team RAQI. All rights reserved.'),
  ar=dict(kind='نموذج أولي في هاكاثون · قائد الفريق', title='ترابط — دعم قرارات التمويل في القطاع غير الربحي',
   short='نموذج أولي عربي يساعد فرق القطاع غير الربحي على رؤية أثر قرار التمويل في قدرة المستفيدين على إكمال مسار الخدمة كاملًا.',
   facts=('قائد فريق راقي', 'هاكاثون تحليل البيانات في القطاع غير الربحي – النسخة الثانية، تنظيم جمعية كفاءات الأهلية لبناء قدرات الشباب', '2026', 'Python وStreamlit'),
   sections=[
    ('السؤال', '<p>السؤال المعتاد: «أي برنامج يستحق التمويل؟». أما ترابط فيسأل سؤالًا آخر: بعض مسارات التمكين سلسلة من مراحل مترابطة، وقد تمنع مرحلة واحدة ضعيفة التمويل المستفيدين من إكمال المسار كله. كيف يرى الفريق ذلك قبل صرف الميزانية؟</p>'),
    ('دوري', '<p>قدت فريق راقي في الهاكاثون: صياغة المشكلة، وتنظيم العمل على الأدلة، وتنسيق بناء النموذج الأولي. رُشّح المشروع للمرحلة الثانية، وهو قيد التقييم للمرحلة النهائية.</p>'),
    ('المنهجية', '<ol class="steps"><li><span><b>تحديد المرحلة المقيِّدة للمسار</b>يبرز النموذج التحليلي المرحلة التي تحدد عدد المستفيدين القادرين على إكمال المسار.</span></li><li><span><b>مقارنة الخيارات قبل الصرف</b>تُقارن بدائل التمويل تحت سقف الميزانية نفسه، مع نتائج قابلة لإعادة الحساب.</span></li><li><span><b>فصل الدليل عن الافتراض</b>تُعرض الأدلة المنشورة وافتراضات المحاكاة ومقترحات الذكاء الاصطناعي منفصلة لمراجعة بشرية.</span></li></ol>'),
    ('النموذج الأولي', '<figure><div class="duo"><div class="frame"><img src="{root}assets/img/tarabut-desktop.webp" width="1140" height="335" loading="lazy" alt="واجهة ترابط على الحاسب مع تبويبات مختبر المحاكاة والأدلة ومسارات الخدمة ومراجعة الذكاء الاصطناعي والاستيراد والمنهجية"></div><div class="frame"><img src="{root}assets/img/tarabut-mobile.webp" width="390" height="350" loading="lazy" alt="واجهة ترابط نفسها على شاشة الجوال"></div></div><figcaption>الواجهة العربية على الحاسب والجوال، والواجهة نفسها تصف أرقام المحاكاة بأنها افتراضية.</figcaption></figure>'),
    ('التحقق والحدود', '<div class="kpis"><div><strong>64</strong><span>اختبار Python ناجحًا دون أي فشل</span></div><div><strong>9</strong><span>فحوص واجهة ناجحة في المتصفح</span></div><div><strong>24</strong><span>وصفًا منشورًا لبرامج وخدمات</span></div><div><strong>5</strong><span>جهات سعودية غير ربحية مصدرًا</span></div></div><div class="callout"><p>ترابط نموذج أولي. نتائج السيناريوهات صادرة عن محاكاة معلنة تشمل 500 سيناريو اضطراب افتراضي، وليست أثرًا اجتماعيًا مقاسًا، ولا توصي بتمويل جهة حقيقية. تبقى المنهجية والشيفرة والنتائج التفصيلية سرية.</p></div>'),
   ],
   rights='© 2026 فريق راقي | RAQI. جميع الحقوق محفوظة.')),
 dict(slug='retail-sales', tools=['Power BI', 'Power Query', 'DAX', 'Star schema'],
  en=dict(kind='Personal project · Power BI', title='Retail Sales Performance',
   short='An end-to-end Power BI report for a fictional retailer: a documented cleaning log, a star-schema model and three report pages built on synthetic data.',
   facts=('Analyst and report developer', 'Portfolio project with synthetic data', '2026', 'Power BI, Power Query, DAX'),
   sections=[
    ('The question', '<p>A fictional retailer wants one trustworthy view of revenue, profit, customers and delivery — and wants to know how much the raw export had to be cleaned before those numbers could be trusted.</p>'),
    ('Approach', '<ol class="steps"><li><span><b>Profile the raw export</b>14,282 order lines loaded from CSV, with problems added on purpose to mirror a real export.</span></li><li><span><b>Clean in Power Query and log every step</b>96 exact duplicates removed, 1,204 region labels standardised, 286 missing channels set to “Unknown”, and 48 rows with missing, zero or negative quantity removed — 14,138 clean rows reach the model.</span></li><li><span><b>Model as a star schema</b>An Orders fact table linked to Products, Customers and Calendar dimensions.</span></li><li><span><b>Write the measures in DAX</b>Revenue, gross profit, gross margin %, orders, average order value, revenue prior year and YoY, return rate and on-time delivery %.</span></li><li><span><b>Design three pages</b>Executive summary, sales analysis and a data-quality page that shows the cleaning log to the reader.</span></li></ol>'),
    ('The report', '<figure><div class="frame"><img src="{root}assets/img/retail-executive.webp" width="1452" height="804" loading="lazy" alt="Executive summary page with revenue, gross profit, margin, orders, average order value and year-on-year growth, a monthly revenue trend and revenue by region, category and channel"></div><figcaption>Executive summary page.</figcaption></figure><figure><div class="frame"><img src="{root}assets/img/retail-sales.webp" width="1452" height="804" loading="lazy" alt="Sales analysis page with units sold, active customers, return rate, average ship days, on-time delivery, monthly orders and a category detail table"></div><figcaption>Sales analysis page.</figcaption></figure><figure><div class="frame"><img src="{root}assets/img/retail-quality.webp" width="1452" height="804" loading="lazy" alt="Data quality page showing the Power Query cleaning log and the number of rows affected by each cleaning step"></div><figcaption>Data quality page: the cleaning log is part of the report, not hidden in the model.</figcaption></figure>'),
    ('Results on synthetic data', '<div class="kpis"><div><strong>$3,184,992</strong><span>revenue, 2024–2025</span></div><div><strong>32.5%</strong><span>gross margin</span></div><div><strong>8,490</strong><span>orders</span></div><div><strong>+11.5%</strong><span>revenue growth 2025 vs 2024</span></div><div><strong>88.6%</strong><span>delivered on time</span></div></div><div class="callout"><p>All company, customer and sales data are synthetic, generated for this portfolio piece. The figures show how the report works; they are not results for a real client.</p></div>'),
   ]),
  ar=dict(kind='مشروع شخصي · Power BI', title='تحليل أداء مبيعات التجزئة',
   short='تقرير Power BI متكامل لمتجر افتراضي: سجل تنظيف موثق، ونموذج نجمي، وثلاث صفحات مبنية على بيانات اصطناعية.',
   facts=('محلل ومطور التقرير', 'مشروع لمعرض الأعمال ببيانات اصطناعية', '2026', 'Power BI وPower Query وDAX'),
   sections=[
    ('السؤال', '<p>يريد متجر افتراضي رؤية موحدة وموثوقة للإيرادات والأرباح والعملاء والتوصيل، ويريد أن يعرف حجم التنظيف الذي احتاجته البيانات الخام قبل الوثوق بهذه الأرقام.</p>'),
    ('المنهجية', '<ol class="steps"><li><span><b>فحص الملف الخام</b>تحميل 14,282 سطر طلب من CSV، مع مشكلات مقصودة تحاكي ملفات التصدير الحقيقية.</span></li><li><span><b>التنظيف في Power Query وتوثيق كل خطوة</b>حذف 96 سطرًا مكررًا، وتوحيد 1,204 من مسميات المناطق، وتعيين 286 قناة ناقصة إلى «Unknown»، وحذف 48 سطرًا بكمية ناقصة أو صفرية أو سالبة؛ فوصل 14,138 سطرًا نظيفًا إلى النموذج.</span></li><li><span><b>بناء نموذج نجمي</b>جدول حقائق للطلبات مرتبط بأبعاد المنتجات والعملاء والتقويم.</span></li><li><span><b>كتابة المقاييس بلغة DAX</b>الإيرادات، ومجمل الربح، وهامش الربح، والطلبات، ومتوسط قيمة الطلب، وإيرادات العام السابق والنمو السنوي، ونسبة المرتجعات، ونسبة التوصيل في الموعد.</span></li><li><span><b>تصميم ثلاث صفحات</b>الملخص التنفيذي، وتحليل المبيعات، وصفحة لجودة البيانات تعرض سجل التنظيف للقارئ.</span></li></ol>'),
    ('التقرير', '<figure><div class="frame"><img src="{root}assets/img/retail-executive.webp" width="1452" height="804" loading="lazy" alt="صفحة الملخص التنفيذي: الإيرادات ومجمل الربح والهامش والطلبات ومتوسط الطلب والنمو السنوي واتجاه الإيرادات الشهري والإيرادات حسب المنطقة والفئة والقناة"></div><figcaption>صفحة الملخص التنفيذي (التقرير باللغة الإنجليزية).</figcaption></figure><figure><div class="frame"><img src="{root}assets/img/retail-sales.webp" width="1452" height="804" loading="lazy" alt="صفحة تحليل المبيعات: الوحدات المباعة والعملاء النشطون ونسبة المرتجعات ومتوسط أيام الشحن والتوصيل في الموعد وجدول تفاصيل الفئات"></div><figcaption>صفحة تحليل المبيعات.</figcaption></figure><figure><div class="frame"><img src="{root}assets/img/retail-quality.webp" width="1452" height="804" loading="lazy" alt="صفحة جودة البيانات: سجل التنظيف في Power Query وعدد الأسطر المتأثرة بكل خطوة"></div><figcaption>صفحة جودة البيانات: سجل التنظيف جزء من التقرير، وليس مخفيًا داخل النموذج.</figcaption></figure>'),
    ('النتائج على بيانات اصطناعية', '<div class="kpis"><div><strong>$3,184,992</strong><span>الإيرادات 2024–2025</span></div><div><strong>32.5%</strong><span>هامش مجمل الربح</span></div><div><strong>8,490</strong><span>طلبًا</span></div><div><strong>+11.5%</strong><span>نمو الإيرادات 2025 مقارنة بـ2024</span></div><div><strong>88.6%</strong><span>توصيل في الموعد</span></div></div><div class="callout"><p>جميع بيانات الشركة والعملاء والمبيعات اصطناعية أُنشئت لهذا المشروع. توضح الأرقام طريقة عمل التقرير، ولا تمثل نتائج عميل حقيقي.</p></div>'),
   ])),
 dict(slug='data-quality', tools=['Data quality', 'Excel', 'Power Query', 'Data migration'],
  en=dict(kind='Professional practice · data management', title='Data Management & Quality',
   short='How I turn scattered stakeholder records into report-ready data: a repeatable workflow from raw files to validated reporting, used across 20,000+ records in the nonprofit sector.',
   facts=('Data Specialist', 'Professional work in the nonprofit sector', '2025–present', 'Excel, Power Query, Power BI'),
   sections=[
    ('The problem', '<p>Records arrive from several sources in different formats: duplicates, blanks, inconsistent names, codes and dates. Reports built directly on them disagree with each other, and managers stop trusting the numbers.</p>'),
    ('The workflow', '<ol class="steps"><li><span><b>Raw data</b>Collect the sources and profile them: row counts, formats, blanks and obvious conflicts.</span></li><li><span><b>Cleaning</b>Remove duplicates, fix blanks where the correct value is known, and isolate invalid values instead of guessing them.</span></li><li><span><b>Standardisation</b>One spelling for names and places, one format for codes, dates and categories.</span></li><li><span><b>Validation</b>Rules and cross-checks for accuracy and completeness, with an exception list for anything that needs a person to decide.</span></li><li><span><b>Reporting</b>KPIs, dashboards and management reports built on the validated layer only.</span></li></ol>'),
    ('Typical deliverables', '<div class="table-scroll"><table class="rules"><thead><tr><th>Deliverable</th><th>What it answers</th></tr></thead><tbody><tr><td>Data dictionary</td><td>What each field means and which values are allowed</td></tr><tr><td>Cleaning rules</td><td>What was changed, why, and how many rows it affected</td></tr><tr><td>Validation checklist and exception report</td><td>Which records still need a decision, and by whom</td></tr><tr><td>Migration mapping</td><td>How each field moves between systems without loss</td></tr><tr><td>Reporting layer</td><td>The KPIs and dashboards that read only from validated data</td></tr></tbody></table></div><p>The demo on the home page shows the same idea on five sample rows: standardise what is certain, remove exact duplicates, and flag what is missing rather than fill it in.</p>'),
    ('Confidentiality', '<div class="callout"><p>This case describes a method, not an organisation. No internal datasets, dashboards, names, figures or screenshots from my employer are shown. The only number used — more than 20,000 records — describes the scale of the work.</p></div>'),
   ]),
  ar=dict(kind='ممارسة مهنية · إدارة البيانات', title='إدارة البيانات وجودتها',
   short='كيف أحوّل سجلات أصحاب المصلحة المتفرقة إلى بيانات جاهزة للتقارير: منهجية متكررة من الملفات الخام إلى تقارير متحقق منها، طُبقت على أكثر من 20,000 سجل في القطاع غير الربحي.',
   facts=('أخصائي بيانات', 'عمل مهني في القطاع غير الربحي', '2025 – الآن', 'Excel وPower Query وPower BI'),
   sections=[
    ('المشكلة', '<p>تصل السجلات من مصادر متعددة وبصيغ مختلفة: تكرارات، وخانات فارغة، وأسماء ورموز وتواريخ غير موحدة. فتتعارض التقارير المبنية عليها مباشرة، ويفقد المديرون الثقة بالأرقام.</p>'),
    ('المنهجية', '<ol class="steps"><li><span><b>البيانات الخام</b>جمع المصادر وفحصها: عدد الأسطر، والصيغ، والفراغات، والتعارضات الظاهرة.</span></li><li><span><b>التنظيف</b>حذف التكرارات، وإكمال الفراغات عندما تكون القيمة الصحيحة معروفة، وعزل القيم غير الصالحة بدل تخمينها.</span></li><li><span><b>التوحيد</b>كتابة واحدة للأسماء والأماكن، وصيغة واحدة للرموز والتواريخ والفئات.</span></li><li><span><b>التحقق</b>قواعد وفحوص متقاطعة للدقة والاكتمال، مع قائمة استثناءات لما يحتاج إلى قرار بشري.</span></li><li><span><b>التقارير</b>مؤشرات ولوحات وتقارير إدارية مبنية على الطبقة المتحقق منها فقط.</span></li></ol>'),
    ('المخرجات المعتادة', '<div class="table-scroll"><table class="rules"><thead><tr><th>المخرج</th><th>ما الذي يجيب عنه</th></tr></thead><tbody><tr><td>قاموس البيانات</td><td>معنى كل حقل والقيم المسموح بها</td></tr><tr><td>قواعد التنظيف</td><td>ما الذي تغيّر، ولماذا، وكم سطرًا تأثر</td></tr><tr><td>قائمة التحقق وتقرير الاستثناءات</td><td>أي السجلات ما زالت تحتاج إلى قرار، ومن يتخذه</td></tr><tr><td>خريطة الترحيل</td><td>كيف ينتقل كل حقل بين الأنظمة دون فقد</td></tr><tr><td>طبقة التقارير</td><td>المؤشرات واللوحات التي تقرأ من البيانات المتحقق منها فقط</td></tr></tbody></table></div><p>العرض التفاعلي في الصفحة الرئيسية يطبق الفكرة نفسها على خمسة سجلات تجريبية: توحيد المؤكد، وحذف المكرر تمامًا، ورصد الناقص بدل تعبئته.</p>'),
    ('السرية', '<div class="callout"><p>تصف هذه الحالة منهجية لا جهة بعينها. لا تُعرض أي بيانات أو لوحات أو أسماء أو أرقام أو لقطات داخلية من جهة عملي. الرقم الوحيد المستخدم — أكثر من 20,000 سجل — يصف حجم العمل فقط.</p></div>'),
   ])),
 dict(slug='nartaqi', tools=['Data literacy', 'Training content', 'Performance measurement'],
  en=dict(kind='Personal initiative · founder', title='Nartaqi — a data literacy programme',
   short='A professional programme I founded to help organisations and individuals read, manage and use data with more confidence.',
   facts=('Founder & programme director', 'Personal initiative', '2026–present', 'Training design'),
   sections=[
    ('Why it exists', '<p>Many teams collect data but are not sure how to check it, read it or turn it into a decision. Nartaqi (Arabic for “we rise”) is my answer: practical, Arabic-first learning about data for people who use it at work.</p>'),
    ('What it covers', '<ol class="steps"><li><span><b>Data analysis</b>Asking the right question and reading results correctly.</span></li><li><span><b>Data management</b>Keeping records consistent, complete and usable.</span></li><li><span><b>Dashboards</b>Designing reports that answer a decision, not just display numbers.</span></li><li><span><b>Performance measurement</b>Defining KPIs that are measurable and owned by someone.</span></li></ol>'),
    ('Where it stands', '<p>Nartaqi started in 2026. I design its learning content and visual identity, and completed Training of Trainers (TOT) with Doroob in 2026 to prepare for delivering it.</p><div class="callout"><p>The programme is at an early stage. No participant numbers or results are claimed here.</p></div>'),
   ]),
  ar=dict(kind='مبادرة شخصية · المؤسس', title='نرتقي — برنامج لثقافة البيانات',
   short='برنامج مهني أسسته لمساعدة الجهات والأفراد على قراءة البيانات وإدارتها واستخدامها بثقة أكبر.',
   facts=('المؤسس ومدير البرنامج', 'مبادرة شخصية', '2026 – الآن', 'تصميم المحتوى التدريبي'),
   sections=[
    ('لماذا نرتقي', '<p>تجمع فرق كثيرة البيانات، لكنها لا تعرف كيف تتحقق منها أو تقرؤها أو تحولها إلى قرار. نرتقي محاولتي للإجابة: تعلم عملي باللغة العربية أولًا لمن يستخدمون البيانات في عملهم.</p>'),
    ('ماذا يغطي', '<ol class="steps"><li><span><b>تحليل البيانات</b>طرح السؤال الصحيح وقراءة النتائج قراءة سليمة.</span></li><li><span><b>إدارة البيانات</b>الحفاظ على سجلات متسقة ومكتملة وقابلة للاستخدام.</span></li><li><span><b>لوحات المعلومات</b>تصميم تقارير تجيب عن قرار، لا تكتفي بعرض الأرقام.</span></li><li><span><b>قياس الأداء</b>تعريف مؤشرات قابلة للقياس ولها مالك واضح.</span></li></ol>'),
    ('أين وصل', '<p>بدأ نرتقي في 2026. أصمم محتواه المعرفي وهويته البصرية، وأكملت برنامج تدريب المدربين (TOT) عبر دروب في 2026 استعدادًا لتقديمه.</p><div class="callout"><p>البرنامج في مرحلة مبكرة، ولا تُعرض هنا أي أعداد مشاركين أو نتائج.</p></div>'),
   ])),
]

SERVICES = {
 'en': [('Power BI dashboards', 'Interactive reports that answer a specific management question, built on a clean model.',
         ['Data model (star schema) and DAX measures', 'One to three report pages', 'Short guide to each KPI']),
        ('Data cleaning & quality', 'Excel or CSV files cleaned, standardised and checked before anyone reports on them.',
         ['Cleaned file and a log of every change', 'Exception list for values that need a decision', 'Data dictionary for the main fields']),
        ('KPI & management reporting', 'Clear indicators and a recurring report that leadership can read in minutes.',
         ['KPI definitions with formula and owner', 'Monthly or quarterly report template', 'Summary of findings and recommendations'])],
 'ar': [('لوحات Power BI', 'تقارير تفاعلية تجيب عن سؤال إداري محدد، مبنية على نموذج بيانات نظيف.',
         ['نموذج بيانات نجمي ومقاييس DAX', 'من صفحة إلى ثلاث صفحات تقرير', 'دليل مختصر لكل مؤشر']),
        ('تنظيف البيانات وجودتها', 'تنظيف ملفات Excel أو CSV وتوحيدها والتحقق منها قبل بناء أي تقرير عليها.',
         ['ملف نظيف مع سجل لكل تعديل', 'قائمة استثناءات للقيم التي تحتاج إلى قرار', 'قاموس بيانات للحقول الرئيسية']),
        ('المؤشرات والتقارير الإدارية', 'مؤشرات واضحة وتقرير دوري تستطيع القيادة قراءته في دقائق.',
         ['تعريف المؤشرات بالصيغة والمالك', 'قالب تقرير شهري أو ربع سنوي', 'ملخص النتائج والتوصيات'])],
}

EXP = {
 'en': [('Feb 2025 – present', 'Data Specialist', 'Nonprofit organisation, Makkah', 'Manage and analyse 20,000+ records: cleaning, standardisation, completeness checks and migration between systems. Business analysis of current operations, root-cause analysis, a six-page Power BI executive dashboard on a unified SharePoint source, and KPIs and periodic reports for management. Responsibilities moved from beneficiary services to supporters and sponsors relations.', True),
        ('2026 – present', 'Founder & Programme Director', 'Nartaqi — data literacy programme', 'Designing learning content on data analysis, data management, dashboards and performance measurement.', True),
        ('2017 – present, seasonal', 'Camp Manager, Hajj operations', 'Al Rifadah Pilgrims Services Company', 'Managed Mina camps serving 5,000–7,000 pilgrims: field operations, task allocation, team performance, coordination with authorities and handling emergencies.', False),
        ('2024', 'Summer Intern, General Department of Privatization', 'Holy Makkah Municipality', 'Collected data, prepared statistics and reports, and improved the accuracy of work outputs.', False)],
 'ar': [('فبراير 2025 – الآن', 'أخصائي بيانات', 'جهة غير ربحية، مكة المكرمة', 'إدارة وتحليل أكثر من 20,000 سجل: التنظيف والتوحيد وفحص الاكتمال والترحيل بين الأنظمة. تحليل الوضع الراهن والأسباب الجذرية، وتطوير لوحة Power BI تنفيذية من ست صفحات بمصدر موحد على SharePoint، ومؤشرات أداء وتقارير دورية للإدارة. تطورت المسؤوليات من خدمات المستفيدين إلى علاقات الداعمين والكفلاء.', True),
        ('2026 – الآن', 'المؤسس ومدير البرنامج', 'نرتقي — برنامج لثقافة البيانات', 'تصميم محتوى معرفي في تحليل البيانات وإدارتها ولوحات المعلومات وقياس الأداء.', True),
        ('2017 – الآن، موسمي', 'مدير مخيمات، عمليات الحج', 'شركة الرفادة لخدمات الحجاج', 'إدارة مخيمات مشعر منى لما بين 5,000 و7,000 حاج: العمليات الميدانية وتوزيع المهام ومتابعة أداء الفرق والتنسيق مع الجهات والتعامل مع الطوارئ.', False),
        ('2024', 'متدرب صيفي، الإدارة العامة للتخصيص', 'أمانة العاصمة المقدسة', 'جمع البيانات وإعداد الإحصاءات والتقارير وتحسين دقة مخرجات العمل.', False)],
}
SKILLS = {
 'en': [('Analysis', 'Data analysis, business analysis, gap and root-cause analysis, KPI development, process improvement'),
        ('BI & tools', 'Power BI, Power Query, DAX, data modelling, Excel, Python for data analysis, SQL and MySQL (fundamentals)'),
        ('Data management', 'Data quality, cleaning, standardisation, validation, migration'),
        ('Working style', 'Stakeholder management, clear communication, teamwork, data-driven decisions')],
 'ar': [('التحليل', 'تحليل البيانات وتحليل الأعمال وتحليل الفجوات والأسباب الجذرية وتطوير المؤشرات وتحسين العمليات'),
        ('ذكاء الأعمال', 'Power BI وPower Query وDAX ونمذجة البيانات وExcel وPython لتحليل البيانات وSQL وMySQL (مستوى أساسي)'),
        ('إدارة البيانات', 'جودة البيانات والتنظيف والتوحيد والتحقق والترحيل'),
        ('أسلوب العمل', 'إدارة أصحاب المصلحة والتواصل الواضح والعمل الجماعي والقرار المبني على البيانات')],
}
CERTS = {
 'en': [('Google Data Analytics Professional Certificate — Google', '2024'), ('Artificial Intelligence Projects — Udemy', '2026'), ('Training of Trainers (TOT) — Doroob', '2026')],
 'ar': [('Google Data Analytics Professional Certificate — Google', '2024'), ('Artificial Intelligence Projects — Udemy', '2026'), ('تدريب المدربين (TOT) — دروب', '2026')],
}
PENDING = {'en': 'Certified Data Management Professional (CDMP)', 'ar': 'شهادة CDMP في إدارة البيانات'}
EDU = {'en': ('B.Sc. Data Science and Analytics', 'College of Computer Science and Engineering, University of Jeddah', 'January 2025'),
       'ar': ('بكالوريوس علوم البيانات وتحليلها', 'كلية علوم وهندسة الحاسبات، جامعة جدة', 'يناير 2025')}
EXTRA = {'en': 'Also completed: stc Data Analyst virtual experience programme (7 hours; a virtual programme, not employment).',
         'ar': 'أكملت أيضًا: تجربة العمل الافتراضي لمحلل بيانات مع stc (7 ساعات؛ برنامج افتراضي وليس وظيفة).'}
COURSES = {
 'en': ['Intensive data analysis bootcamp', 'Data analysis with Excel', 'AI for data science', 'AI fundamentals', 'Research and AI', 'AI in hospitality: challenges and opportunities', 'Business development and strategy', 'Decision-making in crises and disasters', 'Leadership in human resources management', 'Exceptional experiences: guest and customer satisfaction', 'Introduction to cybersecurity', 'Cybersecurity fundamentals', 'Security planning for events', 'Tourism security management'],
 'ar': ['معسكر تدريبي مكثف في تحليل البيانات', 'تحليل البيانات باستخدام Excel', 'الذكاء الاصطناعي لعلم البيانات', 'أساسيات الذكاء الاصطناعي', 'البحث والذكاء الاصطناعي', 'الذكاء الاصطناعي في الضيافة: التحديات والفرص', 'تطوير الأعمال والاستراتيجيات', 'منهجية اتخاذ القرار الصحيح في الأزمات والكوارث', 'قوة القيادة في إدارة الموارد البشرية', 'تجارب استثنائية: إتقان فن رضا الضيوف والعملاء', 'مقدمة في الأمن السيبراني', 'المبادئ الأساسية للأمن السيبراني', 'التخطيط الأمني في الفعاليات', 'إدارة الأمن السياحي'],
}

# ---------------------------------------------------------------- helpers
ICON_MOON = '<svg class="ico-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'
ICON_SUN = '<svg class="ico-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
MARK = '<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="var(--ink)"/><path d="M14 44 26 20l12 24" fill="none" stroke="var(--paper)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M34 32l6 8 10-16" fill="none" stroke="var(--pass)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def url_for(lang, page):
    base = '' if lang == 'en' else 'ar/'
    return f'{base}index.html' if page == 'home' else f'{base}work/{page}.html'

def pretty(path):
    p = path.replace('index.html', '')
    return p[:-5] if p.endswith('.html') else p

def head(lang, title, desc, path, alt_path, root, og_type='website'):
    canon = SITE_URL + '/' + pretty(path)
    alt = SITE_URL + '/' + pretty(alt_path)
    en_url, ar_url = (canon, alt) if lang == 'en' else (alt, canon)
    return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="ar" href="{ar_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/assets/img/og-{lang}.png">
<meta property="og:locale" content="{'en_US' if lang == 'en' else 'ar_SA'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14213D">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/{'ibm-plex-sans-latin-600-normal' if lang == 'en' else 'noto-kufi-arabic-arabic-600-normal'}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/css/site.css">
<script src="{root}assets/js/theme-init.js"></script>
<script defer src="{root}assets/js/site.js"></script>
'''

def header(lang, root, home_link, alt_href):
    s = T[lang]
    nav = ''.join(f'<a href="{home_link}#{i}">{e(l)}</a>' for i, l in s['nav'])
    return f'''<a class="skip" href="#main">{e(s['skip'])}</a>
<header class="top"><nav class="wrap nav" aria-label="{'Main' if lang == 'en' else 'التنقل الرئيسي'}">
<a class="brand" href="{home_link}">{MARK}<span>{e(s['name'])}</span></a>
<div class="navlinks" id="navlinks">{nav}</div>
<div class="tools">
<a class="ctl" href="{alt_href}" lang="{s['other_lang']}" hreflang="{s['other_lang']}">{s['other']}</a>
<button class="ctl" id="theme" type="button" aria-label="{e(s['theme'])}" aria-pressed="false">{ICON_MOON}{ICON_SUN}</button>
<button class="ctl menu-btn" id="menu" type="button" aria-controls="navlinks" aria-expanded="false" aria-label="{e(s['menu'])}">{ICON_MENU}</button>
</div></nav></header>
'''

def footer(lang):
    s = T[lang]
    return f'<footer class="wrap footer"><span>© {YEAR} {e(s["name"])}</span><span>{e(s["footer"])}</span></footer>\n</body>\n</html>\n'

def tools_list(items):
    return '<ul class="tools-used">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>'

def thumb(p, lang, root):
    if p['slug'] == 'tarabut':
        return (f'<div class="thumb composite"><img class="d" src="{root}assets/img/tarabut-desktop-720.webp" width="720" height="212" loading="lazy" alt="{e("TARABUT interface on desktop" if lang=="en" else "واجهة ترابط على الحاسب")}">'
                f'<img class="m" src="{root}assets/img/tarabut-mobile.webp" width="390" height="350" loading="lazy" alt="{e("TARABUT interface on mobile" if lang=="en" else "واجهة ترابط على الجوال")}"></div>')
    if p['slug'] == 'retail-sales':
        return f'<div class="thumb"><img src="{root}assets/img/retail-executive-720.webp" width="720" height="399" loading="lazy" alt="{e("Executive summary page of the Retail Sales Performance Power BI report" if lang=="en" else "صفحة الملخص التنفيذي في تقرير أداء مبيعات التجزئة")}"></div>'
    if p['slug'] == 'data-quality':
        steps = [('Raw data', 'sources, formats'), ('Cleaning', 'duplicates, blanks'), ('Standardise', 'names, codes, dates'), ('Validate', 'rules, exceptions'), ('Report', 'KPIs, dashboards')] if lang == 'en' else \
                [('البيانات الخام', 'المصادر والصيغ'), ('التنظيف', 'التكرار والفراغات'), ('التوحيد', 'الأسماء والرموز'), ('التحقق', 'القواعد والاستثناءات'), ('التقارير', 'المؤشرات واللوحات')]
        return '<div class="thumb"><ol class="flow" aria-label="' + ('Data quality workflow' if lang == 'en' else 'مسار جودة البيانات') + '">' + ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in steps) + '</ol></div>'
    topics = ['Analysis', 'Data management', 'Dashboards', 'Performance'] if lang == 'en' else ['التحليل', 'إدارة البيانات', 'لوحات المعلومات', 'قياس الأداء']
    return '<div class="thumb nartaqi-panel"><strong lang="ar">نرتقي</strong><ul>' + ''.join(f'<li>{e(t)}</li>' for t in topics) + '</ul></div>'

def validator(lang):
    s = T[lang]; v = s['v']
    data = ' '.join(f'data-{k}="{e(val)}"' for k, val in v.items())
    rows = ''
    for rid, city, cfix, amt, afix, res in s['rows']:
        cattr = f' data-fix="{e(cfix)}"' if cfix else ''
        aattr = f' data-fix="{e(afix)}"' if afix else ''
        rows += f'<tr data-result="{res}"><td>{rid}</td><td{cattr}>{e(city)}</td><td class="val"{aattr}>{amt}</td><td><span class="v-state">{e(v["pending"])}</span></td></tr>'
    c = s['v_cols']
    return f'''<div class="validator" id="validator" {data}>
<div class="v-head"><h2>{e(s['v_title'])}</h2><small>{e(s['v_sample'])}</small></div>
<div class="v-scroll"><table class="v-table"><caption class="sr">{e(s['v_title'])}</caption><thead><tr><th scope="col">{c[0]}</th><th scope="col">{c[1]}</th><th scope="col">{c[2]}</th><th scope="col">{c[3]}</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="v-foot"><p class="v-log" aria-live="polite">{e(v['idle'])}</p><button class="btn solid v-run" type="button">{e(v['run'])}</button></div>
<p class="v-note">{e(s['v_note'])}</p>
</div>'''

def jsonld(lang):
    s = T[lang]
    d = {"@context": "https://schema.org", "@type": "Person", "name": s['name'],
         "jobTitle": "Data & Business Analytics Specialist" if lang == 'en' else 'أخصائي إدارة وتحليل البيانات والأعمال',
         "url": SITE_URL + ('/' if lang == 'en' else '/ar/'), "sameAs": [LINKEDIN],
         "address": {"@type": "PostalAddress", "addressLocality": "Makkah", "addressCountry": "SA"},
         "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Jeddah"},
         "knowsAbout": ["Data analysis", "Business intelligence", "Power BI", "Data quality", "Data management", "Business analysis"]}
    if EMAIL:
        d["email"] = "mailto:" + EMAIL
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>\n'

def contact_link(lang):
    s = T[lang]
    if EMAIL:
        return f'<a class="mail" href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>'
    return f'<span class="mail pending-mail" style="border-bottom-color:var(--flag-mark);color:var(--flag)">{e(s["email_missing"])}</span>'

# ---------------------------------------------------------------- pages
def home(lang):
    s = T[lang]; root = '' if lang == 'en' else '../'
    path = url_for(lang, 'home'); alt = url_for(s['other_lang'], 'home')
    title = f"{s['name']} | {s['title']}"
    out = head(lang, title, s['lead'][:155], path, alt, root) + jsonld(lang) + '</head>\n<body>\n'
    out += header(lang, root, 'index.html', 'ar/index.html' if lang == 'en' else '../index.html')
    work = ''
    for p in P:
        c = p[lang]; href = f'work/{p["slug"]}.html'
        work += f'''<article class="entry-w"><div><p class="kind">{e(c['kind'])}</p><h3><a href="{href}">{e(c['title'])}</a></h3><p>{e(c['short'])}</p>{tools_list(p['tools'])}<a class="more" href="{href}" aria-label="{e(s['read'])}: {e(c['title'])}">{e(s['read'])}</a></div>{thumb(p, lang, root)}</article>'''
    svc = ''.join(f'<div class="svc"><h3>{e(h)}</h3><p>{e(d)}</p><h4>{e(s["svc_inc"])}</h4><ul class="ticks">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul></div>' for h, d, items in SERVICES[lang])
    exp = ''.join(f'<li class="{"now" if now else ""}"><time>{e(d)}</time><h3>{e(r)}</h3><p class="org">{e(o)}</p><p>{e(x)}</p></li>' for d, r, o, x, now in EXP[lang])
    skills = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in SKILLS[lang])
    certs = ''.join(f'<li><span>{e(a)}</span><span>{b}</span></li>' for a, b in CERTS[lang])
    certs += f'<li><span>{e(PENDING[lang])}<span class="pending">{e(s["pending"])}</span></span><span></span></li>'
    edu = EDU[lang]
    courses = ''.join(f'<li>{e(x)}</li>' for x in COURSES[lang])
    out += f'''<main id="main">
<div class="wrap hero">
<div>
<p class="role">{e(s['role'])}</p>
<h1>{e(s['name'])}</h1>
<p class="claim">{e(s['claim'])}</p>
<p class="lead">{e(s['lead'])}</p>
<div class="actions"><a class="btn solid" href="#work">{e(s['cta1'])}</a><a class="btn" href="#contact">{e(s['cta2'])}</a></div>
</div>
{validator(lang)}
</div>
<section id="work"><div class="wrap">
<div class="shead"><h2>{e(s['work_h'])}</h2><p>{e(s['work_p'])}</p></div>
<div class="ledger">{work}</div>
</div></section>
<section id="services"><div class="wrap">
<div class="shead"><h2>{e(s['svc_h'])}</h2><p>{e(s['svc_p'])}</p></div>
<div class="services">{svc}</div>
<p class="svc-note">{e(s['svc_note'])}</p>
</div></section>
<section id="experience"><div class="wrap">
<div class="shead"><h2>{e(s['exp_h'])}</h2><p>{e(s['exp_p'])}</p></div>
<div class="exp-grid">
<ol class="timeline">{exp}</ol>
<div>
<div class="cred"><h3>{e(s['edu_h'])}</h3><dl class="skill-list"><div><dt>{e(edu[2])}</dt><dd><b>{e(edu[0])}</b><br>{e(edu[1])}</dd></div></dl></div>
<div class="cred"><h3>{e(s['skills_h'])}</h3><dl class="skill-list">{skills}</dl></div>
<div class="cred"><h3>{e(s['certs_h'])}</h3><ul class="certs">{certs}</ul>
<details class="courses"><summary>{e(s['courses'])}</summary><ul>{courses}</ul></details>
<p class="svc-note">{e(EXTRA[lang])}</p></div>
</div></div>
</div></section>
<section id="contact"><div class="wrap contact">
<div><h2 class="contact-h">{e(s['contact_h'])}</h2><p class="contact-p">{e(s['contact_p'])}</p>
{contact_link(lang)}</div>
<div class="actions"><a class="btn" href="{LINKEDIN}" rel="noopener noreferrer" target="_blank">{e(s['linkedin'])}</a></div>
</div></section>
</main>
'''
    return out + footer(lang)

def case(lang, i):
    p = P[i]; c = p[lang]; s = T[lang]
    root = '../' if lang == 'en' else '../../'
    path = url_for(lang, p['slug']); alt = url_for(s['other_lang'], p['slug'])
    alt_href = ('../ar/work/' if lang == 'en' else '../../work/') + p['slug'] + '.html'
    home_link = '../index.html'
    out = head(lang, f"{c['title']} | {s['name']}", c['short'][:155], path, alt, root, 'article') + '</head>\n<body>\n'
    out += header(lang, root, home_link, alt_href)
    f = s['facts']
    facts = ''.join(f'<div><dt>{e(f[k])}</dt><dd>{e(c["facts"][k])}</dd></div>' for k in range(4))
    body = ''.join(f'<div class="wrap cs-body"><h2>{e(h)}</h2><div class="prose">{html.replace("{root}", root)}</div></div>\n' for h, html in c['sections'])
    rights = f'<p class="wrap rights">{e(c["rights"])}</p>' if c.get('rights') else ''
    nxt = P[(i + 1) % len(P)]
    out += f'''<main id="main">
<div class="wrap cs-head">
<a class="back" href="{home_link}#work">{e(s['back'])}</a>
<p class="cs-kind">{e(c['kind'])}</p>
<h1>{e(c['title'])}</h1>
<p class="summary">{e(c['short'])}</p>
<dl class="facts">{facts}</dl>
</div>
{body}{rights}
<nav class="wrap next" aria-label="{e(s['next'])}"><a href="{home_link}#work">{e(s['back'])}</a><a href="{nxt['slug']}.html">{e(s['next'])}: {e(nxt[lang]['title'])}</a></nav>
</main>
'''
    return out + footer(lang)

def notfound():
    s = T['en']; a = T['ar']
    out = head('en', 'Page not found | ' + s['name'], s['notfound_p'], '404.html', 'ar/index.html', '/')
    out = out.replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"')
    out += '</head>\n<body>\n' + header('en', '/', '/index.html', '/ar/index.html')
    out += f'''<main id="main" class="wrap notfound"><h1>{s['notfound_h']}</h1><p>{s['notfound_p']}</p><p lang="ar" dir="rtl">{a['notfound_h']} {a['notfound_p']}</p><div class="actions"><a class="btn solid" href="/index.html#work">{s['back']}</a><a class="btn" href="/ar/index.html#work" lang="ar">{a['back']}</a></div></main>\n'''
    return out + footer('en')

def write(rel, text):
    f = SITE / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, encoding='utf-8')

def build():
    for lang in ('en', 'ar'):
        write(url_for(lang, 'home'), home(lang))
        for i, p in enumerate(P):
            write(url_for(lang, p['slug']), case(lang, i))
    write('404.html', notfound())
    write('ar.html', '<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=ar/index.html"><link rel="canonical" href="' + SITE_URL + '/ar/"><title>عبدالرحمن ولي</title></head><body><a href="ar/index.html">العربية</a></body></html>\n')
    urls = ['', 'ar/'] + [f'work/{p["slug"]}' for p in P] + [f'ar/work/{p["slug"]}' for p in P]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE_URL}/{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')
    write('_headers', "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; font-src 'self'; script-src 'self'; connect-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'\n/assets/*\n  Cache-Control: public, max-age=604800\n")
    print('email set' if EMAIL else 'EMAIL NOT SET — contact shows a placeholder')
    print('built', len(list(SITE.rglob('*.html'))), 'html files')

if __name__ == '__main__':
    build()
