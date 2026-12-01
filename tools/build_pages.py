#!/usr/bin/env python3
"""Generates index.html (EN), kk.html and ru.html from one content table.
Run: python tools/build_pages.py   (keeps the three languages structurally identical)"""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ['en', 'kk', 'ru']
FILE = {'en': 'index.html', 'kk': 'kk.html', 'ru': 'ru.html'}

# ---- abstract illustrations (no photos: nothing to license) -------------
S = 'viewBox="0 0 120 76" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"'
ART = {
 'ea': f'<svg {S}><rect x="14" y="8" width="92" height="16" rx="3"/><rect x="26" y="30" width="68" height="16" rx="3"/><rect x="38" y="52" width="44" height="16" rx="3"/><path d="M60 24v6M60 46v6"/></svg>',
 'biz': f'<svg {S}><circle cx="18" cy="38" r="9"/><path d="M60 22l16 16-16 16-16-16z"/><circle cx="102" cy="38" r="9"/><path d="M27 38h17M76 38h17"/></svg>',
 'db': f'<svg {S}><ellipse cx="60" cy="16" rx="34" ry="9"/><path d="M26 16v44c0 5 15 9 34 9s34-4 34-9V16M26 38c0 5 15 9 34 9s34-4 34-9"/></svg>',
 'web': f'<svg {S}><rect x="12" y="10" width="96" height="56" rx="4"/><path d="M12 24h96M24 40l-6 6 6 6M96 40l6 6-6 6M54 52l12-14"/></svg>',
 'ux': f'<svg {S}><path d="M10 38c14-22 36-28 50-28s36 6 50 28c-14 22-36 28-50 28S24 60 10 38z"/><circle cx="60" cy="38" r="12"/><path d="M54 38l4 4 8-9"/></svg>',
 'school': f'<svg {S}><path d="M8 68h104M16 68V34l44-22 44 22v34"/><path d="M44 68V50a16 16 0 0 1 32 0v18M16 34h88"/></svg>',
 'robot': f'<svg {S}><rect x="30" y="22" width="60" height="38" rx="8"/><circle cx="48" cy="40" r="6"/><circle cx="72" cy="40" r="6"/><path d="M60 22V10M54 10h12M48 52h24M20 36v10M100 36v10"/></svg>',
 'books': f'<svg {S}><rect x="14" y="48" width="92" height="14" rx="2"/><rect x="22" y="32" width="76" height="14" rx="2"/><rect x="30" y="16" width="60" height="14" rx="2"/><path d="M38 23h24M30 39h30M22 55h40"/></svg>',
 'korea': f'<svg {S}><circle cx="60" cy="38" r="26"/><path d="M34 38a13 13 0 0 1 26 0 13 13 0 0 0 26 0M10 66q10-8 20 0t20 0 20 0 20 0"/></svg>',
 'vol': f'<svg {S}><path d="M60 52S34 36 34 22a13 13 0 0 1 26-3 13 13 0 0 1 26 3c0 14-26 30-26 30z"/><path d="M12 66h96M26 58q12 8 34 8t34-8"/></svg>',
}
KBTU = '<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="14" fill="currentColor"/><text x="32" y="30" text-anchor="middle" font-family="Unbounded,sans-serif" font-weight="700" font-size="15" fill="#0c2231">KB</text><text x="32" y="48" text-anchor="middle" font-family="Unbounded,sans-serif" font-weight="700" font-size="15" fill="#0c2231">TU</text></svg>'
ICON = {
 'mail': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'github': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M12 .5A11.5 11.5 0 0 0 .5 12a11.5 11.5 0 0 0 7.86 10.92c.58.1.79-.25.79-.55v-2.1c-3.2.7-3.88-1.36-3.88-1.36-.53-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.26.72-1.55-2.55-.29-5.24-1.28-5.24-5.69 0-1.26.45-2.29 1.19-3.09-.12-.29-.52-1.47.11-3.06 0 0 .97-.31 3.18 1.18a11 11 0 0 1 5.79 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.77.11 3.06.74.8 1.19 1.83 1.19 3.09 0 4.42-2.7 5.4-5.27 5.68.41.36.78 1.06.78 2.14v3.17c0 .3.2.66.8.55A11.5 11.5 0 0 0 23.5 12 11.5 11.5 0 0 0 12 .5Z"/></svg>',
 'linkedin': '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05a3.74 3.74 0 0 1 3.37-1.85c3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12ZM7.12 20.45H3.56V9h3.56v11.45Z"/></svg>',
}
GITHUB = 'https://github.com/Serikova-Shugyla'
LINKEDIN = 'https://www.linkedin.com/in/shugyla-serikova-b15994382'

# ---- shared (language-independent) data ---------------------------------
CERTS = [('PowerBI for Beginners: Sales Data Exploration', 'Coursera'),
         ('Core Generative AI Skills', 'KBTU Academy · Cisco Networking Academy'),
         ('Introduction to Modern AI', 'KBTU Academy · Cisco Networking Academy'),
         ('Prompt Like an Engineer', 'KBTU Academy · Cisco Networking Academy'),
         ('Introduction to Cybersecurity', 'KBTU Academy · Cisco Networking Academy'),
         ('Build your Resume with AI', 'KBTU Academy · Cisco Networking Academy'),
         ('Build your Resume with AI', 'Cisco Networking Academy')]
SHOTS = {  # project -> [(file, en, kk, ru)]
 'minilms': [('minilms-dashboard', 'Student dashboard', 'Студент тақтасы', 'Панель студента'),
             ('minilms-journal', 'Student journal', 'Студент журналы', 'Журнал студента')],
 'equalwork': [('equalwork-overview', 'Inclusive Job Search scenario', '«Inclusive Job Search» сценарийі', 'Сценарий «Inclusive Job Search»'),
               ('equalwork-research', 'Research choices and outcomes', 'Зерттеу таңдаулары мен нәтижелері', 'Выбор в исследовании и последствия')],
 'daybuddy': [('daybuddy-feed', 'DayBuddy activity feed', 'DayBuddy белсенділік лентасы', 'Лента активностей DayBuddy'),
              ('daybuddy-login', 'Sign in', 'Кіру', 'Вход'),
              ('daybuddy-signup', 'Create an account', 'Тіркелу', 'Создание аккаунта')],
}
COURSE_IMG = [('enterprise-architecture', 927, 620), ('business-is', 960, 720), ('databases', 740, 740), ('web-development', 428, 429), ('ethical-design', 1200, 900)]
COURSE_ALT = {
 'en': ['Enterprise architecture layers: Business, Data, Application, Technology', 'Fundamental roles of information systems in business', 'Database storage illustration', 'Web application development: databases, platforms and languages', 'Ethical interface design wheel: inclusion, privacy, autonomy, transparency, well-being'],
 'kk': ['Кәсіпорын архитектурасының қабаттары: бизнес, деректер, қосымша, технология', 'Бизнестегі ақпараттық жүйелердің негізгі рөлдері', 'Дерекқорды сақтау иллюстрациясы', 'Веб-қосымшаларды әзірлеу: дерекқорлар, платформалар және тілдер', 'Этикалық интерфейс дизайны шеңбері: инклюзия, құпиялық, автономия, ашықтық, әл-ауқат'],
 'ru': ['Слои архитектуры предприятия: бизнес, данные, приложения, технологии', 'Основные роли информационных систем в бизнесе', 'Иллюстрация хранения данных', 'Разработка веб-приложений: базы данных, платформы и языки', 'Колесо этичного дизайна интерфейсов: инклюзия, приватность, автономия, прозрачность, благополучие'],
}
MAIL = {'en': 'Write to me in Outlook', 'kk': 'Outlook арқылы жазу', 'ru': 'Написать в Outlook'}

# ---- translations ---------------------------------------------------------
T = {
'en': dict(
 lang='en', title='Serikova Shugyla · SSA portfolio', skip='Skip to content',
 desc='Portfolio of Shugyla Serikova, third-year Information Systems student at KBTU and aspiring data analyst: projects, education, certificates and goals.',
 nav=['About me', 'Projects', 'Education', 'Certificates', 'Interests', 'My goals', 'Contact'],
 langlabel='Language', theme='Toggle dark theme', menu='Menu',
 first='Serikova', last='Shugyla', role='IT student · future data analyst',
 quote='“It always seems impossible until it’s done.”', qby='Nelson Mandela',
 cta='See my projects', portrait='Portrait of Shugyla Serikova',
 about='About me',
 bio='I am a third-year Information Systems student at KBTU. I like collecting, cleaning and analysing data, and SQL, Excel and Python are the tools I reach for first. In team projects I have built a web frontend and a sign-in backend, and I am now looking for a data analyst internship.',
 sk_h=['Data', 'Web'], sk=[['SQL', 'Excel', 'Python', 'Power BI'], ['Frontend', 'Interface design', 'Backend authentication']],
 projects='Selected projects', open='Open the interface',
 pj=[('minilms', 'Team project · Frontend · Interface design', 'MiniLMS', 'A learning platform for students and teachers. My contribution was frontend development and interface design.'),
     ('equalwork', 'Pair project · Game scenario · SDG 10', 'EqualWork', 'A game scenario we developed in a pair for KBTU GameLab’s DPG Simulator about accessible employment for people with disabilities. It is connected to SDG 10, Reduced Inequalities.'),
     ('daybuddy', 'Team web project · Backend · Authentication', 'DayBuddy', 'A web project for finding companions for shared activities. My contribution focused on backend authentication and the sign-in flow.')],
 edu='Education', uni='Kazakh-British Technical University', school_u='School of Information Technology and Engineering',
 prog='Information Systems', year='Year 3', chips=['SITE', 'IS'],
 hs='Beineu Gymnasium', hs_p='Beineu district, Mangystau Region. I did well in mathematics and informatics and chose them for the university entrance test (UNT) that took me to KBTU.',
 rb='Robotics & olympiads', rb_p='At school I was involved in robotics and took part in informatics olympiads.',
 courses='Coursework',
 co=[('Enterprise Architecture', 'I studied the phases of enterprise architecture and how large companies use IT to enter the market in new ways.'),
     ('Fundamentals of Business for Information Systems', 'I analysed business cases and connected proposed solutions to real situations.'),
     ('Databases', 'I used database management systems to store, search, update and manage data quickly and reliably.'),
     ('Web Development', 'I learned the difference between frontend and backend by building a real website and defending the team project at the end of the semester.'),
     ('Ethical Digital Design', 'I learned to design accessible interfaces with people’s rights and emotions in mind, not only appearance.')],
 certs='Certificates', ints='Interests',
 it=[('books', 'On my bookshelf', 'I read only in Kazakh. Right now I am reading “Özbekäli jäne mädeni maidan” and Abai’s Book of Words.'),
     ('korea', 'Korean language & culture', 'Watching Korean series and shows sparked my interest in Korea and helped me pick up some of the language.'),
     ('vol', 'Volunteering', 'This year I volunteered at the student welcome event for KBTU’s 25th anniversary: my first big volunteering experience, with many new people and friends.')],
 goals='My goals',
 gl=[('SQL', 'Practise joins and window functions by analysing monthly sales data and explaining one meaningful trend.'),
     ('Power BI', 'Clean a dataset with Power Query, write DAX measures and build a sales dashboard.'),
     ('Python & open data', 'Analyse a public dataset with pandas and document the findings in a GitHub repository.'),
     ('GitHub portfolio', 'Publish two small analysis projects with a clear README, charts and conclusions.'),
     ('Internship', 'Apply for a data analyst internship once the portfolio is ready, and keep growing hard and soft skills.')],
 contact='Contact', priv='Privacy',
 priv_p='This site shares only information and images I have approved: no address, phone number or grades. It uses no cookies or analytics. Your language and theme choice is saved in this browser only. Fonts are loaded from Google Fonts. The GitHub and LinkedIn links lead to external sites.',
 close='Close', prev='Previous', nxt='Next', mailtxt='Email', ill='Abstract illustration',
 nojs='Email: s_serikova [at] kbtu.kz'),
'kk': dict(
 lang='kk', title='Серікова Шұғыла · SSA portfolio', skip='Мазмұнға өту',
 desc='Серікова Шұғыла, ҚБТУ-дың Ақпараттық жүйелер мамандығының 3-курс студенті және болашақ деректер талдаушысының портфолиосы: жобалар, білім, сертификаттар, мақсаттар.',
 nav=['Мен туралы', 'Жобалар', 'Білім', 'Сертификаттар', 'Қызығушылықтар', 'Мақсаттарым', 'Байланыс'],
 langlabel='Тіл', theme='Қараңғы тақырыпты ауыстыру', menu='Мәзір',
 first='Серікова', last='Шұғыла', role='IT студенті · болашақ деректер талдаушысы',
 quote='«Орындалғанға дейін бәрі мүмкін еместей көрінеді».', qby='Нельсон Мандела',
 cta='Жобаларымды көру', portrait='Серікова Шұғыланың портреті',
 about='Мен туралы',
 bio='Мен ҚБТУ-дың Ақпараттық жүйелер мамандығының үшінші курс студентімін. Деректерді жинау, тазалау және талдау маған ұнайды, ал SQL, Excel және Python — ең алдымен қолданатын құралдарым. Командалық жобаларда веб-фронтенд пен жүйеге кіру бэкендін жасадым, қазір деректер талдаушысы тағылымдамасын іздеп жүрмін.',
 sk_h=['Деректер', 'Веб'], sk=[['SQL', 'Excel', 'Python', 'Power BI'], ['Фронтенд', 'Интерфейс дизайны', 'Бэкенд аутентификациясы']],
 projects='Таңдаулы жобалар', open='Интерфейсті ашу',
 pj=[('minilms', 'Командалық жоба · Фронтенд · Интерфейс дизайны', 'MiniLMS', 'Студенттер мен оқытушыларға арналған оқу платформасы. Менің үлесім — фронтенд әзірлеу және интерфейсті жобалау.'),
     ('equalwork', 'Жұппен жасалған жоба · Ойын сценарийі · ТДМ 10', 'EqualWork', 'Жұппен ҚБТУ GameLab жасаған DPG Simulator ойынына мүгедектігі бар адамдар үшін жұмысқа орналасуды қолжетімді ететін жаңа сценарий қостық. Ол ТДМ 10 — теңсіздікті азайту мақсатына негізделген.'),
     ('daybuddy', 'Командалық веб-жоба · Бэкенд · Аутентификация', 'DayBuddy', 'Бірге уақыт өткізетін серік табуға арналған веб-жоба. Менің үлесім — бэкендтегі аутентификация және жүйеге кіру процесі.')],
 edu='Білім', uni='Қазақстан-Британ техникалық университеті', school_u='Ақпараттық технологиялар және инженерия мектебі',
 prog='Ақпараттық жүйелер', year='3-курс', chips=['АТЖИМ', 'АЖ'],
 hs='Бейнеу гимназиясы', hs_p='Маңғыстау облысы, Бейнеу ауданы. Математика мен информатиканы жақсы оқыдым, соларды ҰБТ-ға таңдап, ҚБТУ-ға оқуға түстім.',
 rb='Робототехника және олимпиадалар', rb_p='Мектепте робототехникамен айналысып, информатикадан әртүрлі олимпиадаларға қатыстым.',
 courses='Өткен пәндерім',
 co=[('Кәсіпорын архитектурасы', 'Кәсіпорын архитектурасының кезеңдерін және ірі компаниялардың нарыққа жаңа түрде шығу үшін IT-ді қалай қолданатынын үйрендім.'),
     ('Ақпараттық жүйелерге арналған бизнес негіздері', 'Бизнес-кейстерді талдап, шешімдерді нақты өмірмен байланыстыруды үйрендім.'),
     ('Дерекқорлар', 'Деректерді оңай сақтау, жылдам іздеу, жаңарту және басқару үшін дерекқорды басқару жүйелерін қолдандым.'),
     ('Веб-әзірлеу', 'Фронтенд пен бэкендтің айырмашылығын түсініп, нақты сайт жасадым; семестр соңында командалық жобаны қорғадық.'),
     ('Этикалық цифрлық дизайн', 'Сайт дизайнын тек әдемілікке емес, адамның құқықтары мен эмоцияларын ескеріп, қолжетімді етіп жасауды үйрендім.')],
 certs='Сертификаттар', ints='Қызығушылықтар',
 it=[('books', 'Кітап сөресі', 'Кітапты тек қазақ тілінде оқимын. Қазір «Өзбекәлі және мәдени майдан» мен Абайдың қара сөздерін оқып жүрмін.'),
     ('korea', 'Корей тілі мен мәдениеті', 'Кореяға қызығушылығым телехикаялар мен шоулардан басталды. Соларды көріп жүріп, тілін аздап үйрендім.'),
     ('vol', 'Еріктілік', 'Биыл ҚБТУ-дың 25 жылдығына арналған студенттерді қабылдау іс-шарасында ерікті болдым. Бұл менің алғашқы үлкен тәжірибем еді: көп адаммен танысып, дос таптым.')],
 goals='Мақсаттарым',
 gl=[('SQL', 'Айлық сатуды талдап, бір маңызды трендті түсіндіру арқылы joins пен window functions жаттығу.'),
     ('Power BI', 'Power Query арқылы деректерді тазалап, DAX шараларын жазып, сату тақтасын құру.'),
     ('Python және ашық деректер', 'Ашық деректер жиынын pandas арқылы талдап, нәтижені GitHub репозиторийінде құжаттау.'),
     ('GitHub портфолиосы', 'Түсінікті README, графиктері мен қорытындысы бар екі шағын талдау жобасын жариялау.'),
     ('Тағылымдама', 'Портфолио дайын болған соң, деректер талдаушысы тағылымдамасына өтініш беріп, хард және софт скиллдарды дамыта беру.')],
 contact='Байланыс', priv='Құпиялық',
 priv_p='Сайтта мен мақұлдаған ақпарат пен суреттер ғана жарияланады: мекенжай, телефон нөмірі және бағалар жоқ. Cookie-файлдар мен аналитика қолданылмайды. Тіл мен тақырып таңдауы тек осы браузерде сақталады. Қаріптер Google Fonts-тан жүктеледі. GitHub пен LinkedIn сілтемелері сыртқы сайттарды ашады.',
 close='Жабу', prev='Алдыңғы', nxt='Келесі', mailtxt='Пошта', ill='Абстрактілі иллюстрация',
 nojs='Пошта: s_serikova [at] kbtu.kz'),
'ru': dict(
 lang='ru', title='Серикова Шугыла · SSA portfolio', skip='К содержанию',
 desc='Портфолио Шугылы Сериковой, студентки третьего курса КБТУ по направлению «Информационные системы» и будущего аналитика данных: проекты, образование, сертификаты, цели.',
 nav=['Обо мне', 'Проекты', 'Образование', 'Сертификаты', 'Интересы', 'Мои цели', 'Контакты'],
 langlabel='Язык', theme='Переключить тёмную тему', menu='Меню',
 first='Серикова', last='Шугыла', role='Студентка-айтишница · будущий аналитик данных',
 quote='«Это всегда кажется невозможным, пока не будет сделано».', qby='Нельсон Мандела',
 cta='Посмотреть проекты', portrait='Портрет Шугылы Сериковой',
 about='Обо мне',
 bio='Я студентка третьего курса КБТУ по направлению «Информационные системы». Мне нравится собирать, очищать и анализировать данные, а SQL, Excel и Python — мои основные инструменты. В командных проектах я делала веб-фронтенд и бэкенд для входа в систему, а сейчас ищу стажировку аналитика данных.',
 sk_h=['Данные', 'Веб'], sk=[['SQL', 'Excel', 'Python', 'Power BI'], ['Фронтенд', 'Дизайн интерфейсов', 'Бэкенд-аутентификация']],
 projects='Избранные проекты', open='Открыть интерфейс',
 pj=[('minilms', 'Командный проект · Фронтенд · Дизайн интерфейса', 'MiniLMS', 'Учебная платформа для студентов и преподавателей. Мой вклад — фронтенд-разработка и дизайн интерфейса.'),
     ('equalwork', 'Проект в паре · Игровой сценарий · ЦУР 10', 'EqualWork', 'В паре мы создали сценарий для DPG Simulator от KBTU GameLab о доступном трудоустройстве людей с инвалидностью. Сценарий связан с ЦУР 10 — сокращением неравенства.'),
     ('daybuddy', 'Командный веб-проект · Бэкенд · Аутентификация', 'DayBuddy', 'Веб-проект для поиска компании для совместного досуга. Мой вклад — аутентификация на бэкенде и процесс входа в систему.')],
 edu='Образование', uni='Казахстанско-Британский технический университет', school_u='Школа информационных технологий и инженерии',
 prog='Информационные системы', year='3-й курс', chips=['ШИТиИ', 'ИС'],
 hs='Бейнеуская гимназия', hs_p='Бейнеуский район Мангистауской области. Хорошо училась по математике и информатике, выбрала их для ЕНТ и поступила в КБТУ.',
 rb='Робототехника и олимпиады', rb_p='В школе я занималась робототехникой и участвовала в олимпиадах по информатике.',
 courses='Изученные дисциплины',
 co=[('Архитектура предприятия', 'Изучила этапы архитектуры предприятия и то, как крупные компании используют ИТ, чтобы выходить на рынок по-новому.'),
     ('Основы бизнеса для информационных систем', 'Разбирала бизнес-кейсы и связывала предлагаемые решения с реальными ситуациями.'),
     ('Базы данных', 'Работала с системами управления базами данных: быстро хранить, искать, обновлять данные и управлять ими.'),
     ('Веб-разработка', 'Поняла разницу между фронтендом и бэкендом, создав настоящий сайт; в конце семестра мы защитили командный проект.'),
     ('Этичный цифровой дизайн', 'Училась проектировать доступные сайты с учётом прав и эмоций людей, а не только внешней красоты.')],
 certs='Сертификаты', ints='Интересы',
 it=[('books', 'Книжная полка', 'Я читаю только на казахском языке. Сейчас читаю «Өзбекәлі және мәдени майдан» и «Слова назидания» Абая.'),
     ('korea', 'Корейский язык и культура', 'Интерес к Корее начался с сериалов и шоу. Благодаря им я немного выучила язык.'),
     ('vol', 'Волонтёрство', 'В этом году я была волонтёром на мероприятии по приёму студентов к 25-летию КБТУ. Это мой первый большой опыт: много новых знакомств и друзей.')],
 goals='Мои цели',
 gl=[('SQL', 'Потренировать join’ы и оконные функции: проанализировать месячные продажи и объяснить один значимый тренд.'),
     ('Power BI', 'Очистить данные в Power Query, написать меры DAX и собрать дашборд по продажам.'),
     ('Python и открытые данные', 'Проанализировать открытый набор данных с помощью pandas и оформить выводы в репозитории GitHub.'),
     ('Портфолио на GitHub', 'Опубликовать два небольших аналитических проекта с понятным README, графиками и выводами.'),
     ('Стажировка', 'Когда портфолио будет готово, откликнуться на стажировку аналитика данных и продолжать развивать хард- и софт-скиллы.')],
 contact='Контакты', priv='Конфиденциальность',
 priv_p='На сайте опубликованы только одобренные мной сведения и изображения: без адреса, номера телефона и оценок. Cookie и аналитика не используются. Выбор языка и темы сохраняется только в этом браузере. Шрифты загружаются из Google Fonts. Ссылки на GitHub и LinkedIn ведут на внешние сайты.',
 close='Закрыть', prev='Назад', nxt='Вперёд', mailtxt='Почта', ill='Абстрактная иллюстрация',
 nojs='Почта: s_serikova [at] kbtu.kz'),
}
IDX = {'en': 0, 'kk': 1, 'ru': 2}
IDS = ['about', 'work', 'edu', 'certificates', 'life', 'goals', 'contact']

def zoom(img, alt, folder, cls):
    name, w, h = img
    return f'<button class="zoom {cls}" type="button" aria-haspopup="dialog" aria-label="{e(alt)}"><img src="assets/{folder}/{name}.png" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy"></button>'

def page(l):
    t = T[l]; i = IDX[l]
    h = []
    a = h.append
    alts = {l2: FILE[l2] for l2 in LANGS}
    a(f'<!doctype html>\n<html lang="{l}">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">')
    a(f'<title>{e(t["title"])}</title>\n<meta name="description" content="{e(t["desc"])}">\n<meta name="theme-color" content="#08161f">')
    a(f'<meta property="og:type" content="website">\n<meta property="og:title" content="{e(t["title"])}">\n<meta property="og:description" content="{e(t["desc"])}">\n<meta property="og:locale" content="{ {"en": "en_US", "kk": "kk_KZ", "ru": "ru_RU"}[l] }">')
    for l2 in LANGS:
        a(f'<link rel="alternate" hreflang="{l2}" href="{FILE[l2]}">')
    a('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>')
    a('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700&family=Unbounded:wght@500;700&display=swap&subset=cyrillic,cyrillic-ext,latin">')
    a('<script>try{var s=localStorage.getItem("ssa-theme")||(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");document.documentElement.dataset.theme=s}catch(e){document.documentElement.dataset.theme="dark"}</script>')
    a('<link rel="stylesheet" href="assets/style.css">\n<script src="assets/ui.js" defer></script>\n</head>\n<body>')
    a(f'<a class="skip" href="#main">{e(t["skip"])}</a>')
    # header
    a('<header>\n<a class="brand" href="#main">SSA<span> portfolio</span></a>\n<nav id="site-nav">')
    for k, lab in enumerate(t['nav']):
        a(f'<a href="#{IDS[k]}">{e(lab)}</a>')
    a(f'</nav>\n<div class="controls">\n<div class="lang" role="group" aria-label="{e(t["langlabel"])}">')
    for code, lab in (('kk', 'ҚАЗ'), ('ru', 'РУС'), ('en', 'ENG')):
        cur = ' aria-current="page"' if code == l else ''
        a(f'<a data-language="{code}" href="{FILE[code]}" lang="{code}" hreflang="{code}"{cur}>{lab}</a>')
    a(f'</div>\n<button id="theme" type="button" aria-label="{e(t["theme"])}" title="{e(t["theme"])}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg></button>')
    a(f'<button id="menu" type="button" aria-expanded="false" aria-controls="site-nav">{e(t["menu"])}</button>\n</div>\n</header>\n<main id="main">')
    # hero
    a('<section class="hero">\n<svg class="trend" viewBox="0 0 800 500" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="grid" d="M0 125H800M0 250H800M0 375H800"/><path class="line" pathLength="1" d="M0 430C90 410 150 330 230 345S350 260 430 250 560 160 640 130 740 60 800 40"/><g class="dots"><circle cx="230" cy="345" r="6"/><circle cx="430" cy="250" r="6"/><circle cx="640" cy="130" r="6"/><circle cx="800" cy="40" r="6"/></g></svg>')
    a(f'<div class="hero-text">\n<h1><span>{e(t["first"])}</span><span>{e(t["last"])}</span></h1>\n<p class="role">{e(t["role"])}</p>')
    a(f'<blockquote class="quote"><p>{e(t["quote"])}</p><footer>{e(t["qby"])}</footer></blockquote>\n<a class="cta" href="#work">{e(t["cta"])}</a>\n</div>')
    a(f'<figure class="portrait"><img src="assets/portrait.jpg" width="853" height="1280" alt="{e(t["portrait"])}"></figure>\n</section>')
    # about
    a(f'<section id="about">\n<h2>{e(t["about"])}</h2>\n<div class="about-grid">\n<p class="bio">{e(t["bio"])}</p>\n<div class="skills">')
    for hh, items in zip(t['sk_h'], t['sk']):
        a(f'<h3>{e(hh)}</h3>\n<ul>' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>')
    a('</div>\n</div>\n</section>')
    # projects
    a(f'<section id="work">\n<h2>{e(t["projects"])}</h2>\n<div class="grid projects">')
    for key, meta, name, desc in t['pj']:
        a('<article class="project">')
        a(f'<button class="project-preview" type="button" aria-haspopup="dialog" aria-label="{e(t["open"])}: {e(name)}">')
        for n, (f, *alt) in enumerate(SHOTS[key]):
            hid = ' hidden' if n else ''
            a(f'<img src="assets/projects/{f}.webp" alt="{e(alt[i])}" loading="lazy"{hid}>')
        a(f'<span class="hint">{e(t["open"])} · {len(SHOTS[key])}</span></button>')
        a(f'<small>{e(meta)}</small>\n<h3>{e(name)}</h3>\n<p>{e(desc)}</p>\n</article>')
    a('</div>\n</section>')
    # education
    a(f'<section id="edu">\n<h2>{e(t["edu"])}</h2>\n<article class="uni">\n<div class="uni-logo"><img src="assets/kbtu-logo.png" width="250" height="251" alt="KBTU"></div>\n<div>')
    a(f'<h3 class="uni-name">{e(t["uni"])}</h3>\n<p class="uni-school">{e(t["school_u"])}</p>')
    a(f'<p class="edu-meta">{e(t["prog"])} · {e(t["year"])} · 2024–2028</p>\n<p class="chips">' + ''.join(f'<span>{c}</span>' for c in t['chips']) + '</p>\n</div>\n</article>')
    a(f'<div class="school-row">\n<article class="card art-card"><div class="art" role="img" aria-label="{e(t["ill"])}">{ART["school"]}</div>\n<h3>{e(t["hs"])}</h3>\n<p>{e(t["hs_p"])}</p></article>')
    a(f'<article class="card art-card"><div class="art" role="img" aria-label="{e(t["ill"])}">{ART["robot"]}</div>\n<h3>{e(t["rb"])}</h3>\n<p>{e(t["rb_p"])}</p></article>\n</div>')
    a(f'<h3 class="sub">{e(t["courses"])}</h3>')
    for n, (name, text) in enumerate(t['co']):
        zb = zoom(COURSE_IMG[n], COURSE_ALT[l][n], 'courses', 'course-zoom')
        a(f'<details id="course-{n}">\n<summary>{e(name)}</summary>\n<div class="course-body"><p>{e(text)}</p>{zb}</div>\n</details>')
    a('</section>')
    # certificates (same frame size for all, no dates shown; dates are on the certificates)
    a(f'<section id="certificates">\n<h2>{e(t["certs"])}</h2>\n<div class="grid certs">')
    for n, (name, org) in enumerate(CERTS, 1):
        a(f'<article class="cert"><button class="zoom cert-frame" type="button" aria-haspopup="dialog" aria-label="{e(name)}"><img loading="lazy" width="2000" height="1333" alt="{e(name)}" src="assets/certificates/course-{n}.jpg"></button>\n<h3 lang="en">{e(name)}</h3>\n<p>{e(org)}</p></article>')
    a('</div>\n</section>')
    # interests
    a(f'<section id="life">\n<h2>{e(t["ints"])}</h2>\n<div class="grid ints">')
    for art, name, text in t['it']:
        a(f'<article class="card art-card"><div class="art" role="img" aria-label="{e(t["ill"])}">{ART[art]}</div>\n<h3>{e(name)}</h3>\n<p>{e(text)}</p></article>')
    a('</div>\n</section>')
    # goals
    a(f'<section id="goals">\n<h2>{e(t["goals"])}</h2>\n<ol class="goals">')
    for name, text in t['gl']:
        a(f'<li><h3>{e(name)}</h3><p>{e(text)}</p></li>')
    a('</ol>\n</section>')
    # contact
    a(f'<section id="contact">\n<h2>{e(t["contact"])}</h2>\n<ul class="links">')
    a(f'<li><a class="mail" href="#contact" data-user="s_serikova" data-domain="kbtu.kz" data-label="{e(MAIL[l])}">{ICON["mail"]}<span>Outlook</span></a></li>')
    a(f'<li><a href="{GITHUB}" rel="noopener" target="_blank">{ICON["github"]}<span>GitHub</span></a></li>')
    a(f'<li><a href="{LINKEDIN}" rel="noopener" target="_blank">{ICON["linkedin"]}<span>LinkedIn</span></a></li>\n</ul>')
    a(f'<details class="privacy"><summary>{e(t["priv"])}</summary><p>{e(t["priv_p"])}</p></details>\n</section>\n</main>')
    a('<footer class="site-footer"><span>SSA portfolio</span><span>KBTU · 2024–2028</span></footer>')
    a(f'<dialog id="lightbox" aria-label="{e(t["open"])}">\n<button class="lb-close" type="button" aria-label="{e(t["close"])}">✕</button>\n<figure><img alt=""><figcaption></figcaption></figure>\n<button class="lb-prev" type="button" aria-label="{e(t["prev"])}">←</button>\n<button class="lb-next" type="button" aria-label="{e(t["nxt"])}">→</button>\n</dialog>\n</body>\n</html>')
    return '\n'.join(h) + '\n'

for l in LANGS:
    (ROOT / FILE[l]).write_text(page(l), encoding='utf-8')
    print('wrote', FILE[l])
