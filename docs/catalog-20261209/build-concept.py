# One-off generator for the catalog concept pages (output = static HTML committed to the repo).
import json, pathlib, html, sys
site = pathlib.Path(sys.argv[1])
PREVIEW = '--preview' in sys.argv
E = html.escape

BRANDS = [
 dict(key='saf', name='SAF', full='Saponificio Artigianale Fiorentino', page='saf.html', cls='saf',
  h1='Мыло SAF оптом — Saponificio Artigianale Fiorentino',
  title='Мыло SAF оптом — Saponificio Artigianale Fiorentino | АМЛкорп',
  desc='Флорентийское мыло SAF оптом: твёрдое мыло в печатных обёртках и жидкое мыло. Каталог без регистрации, оптовые условия по запросу.',
  pos='Флорентийская мыловарня, основана в 1999 году. Твёрдое мыло в бумажных обёртках с печатной графикой и жидкое мыло во флаконах с дозатором.',
  summary='Твёрдое и жидкое мыло',
  facts=[('Происхождение','Флоренция, Италия'),('Основана','1999 год, по данным производителя'),('В нашем ассортименте','твёрдое и жидкое мыло')],
  hero=('assets/customer-bar-soap.jpg','Коробка мыла SAF в цитрусовых печатных обёртках',1200,1200,'cover'),
  cats=[
   ('Твёрдое мыло','Бруски в индивидуальных обёртках с печатной графикой. Ароматы и вес — в каталоге SAF.','assets/customer-bar-soap.jpg','Мыло SAF в цитрусовых печатных обёртках',1200,1200,'cover',None),
   ('Жидкое мыло','Флакон с дозатором и бумажной этикеткой. Ароматы и объёмы — в каталоге SAF.','assets/customer-liquid-soap.jpg','Жидкое мыло SAF Kumquat and Lime с дозатором',1200,1200,'contain',None),
  ]),
 dict(key='whispy', name='Whispy', full='', page='whispy.html', cls='whispy',
  h1='Whispy оптом — диффузоры, спреи и ароматы для автомобиля',
  title='Whispy оптом — диффузоры, спреи, ароматизаторы для авто | АМЛкорп',
  desc='Ароматы Whispy оптом: диффузоры с палочками, спреи для текстиля, ароматизаторы для автомобиля и аромасаше. Каталог без регистрации.',
  pos='Бренд ароматов для дома, гардероба и автомобиля; название — от английского whisper, «шёпот». Собственное производство, на базе Whispy выпускается и продукция под маркой клиента.',
  summary='Диффузоры, спреи, авто, саше',
  facts=[('Производство','собственное'),('В нашем ассортименте','диффузоры, спреи для текстиля, ароматизаторы для автомобиля, аромасаше'),('Под вашей маркой','форматы для СТМ — на отдельной странице')],
  hero=('assets/scene-wholesale-diffuser.jpg','Диффузор Whispy на прилавке магазина',1680,1260,'cover'),
  cats=[
   ('Диффузоры с палочками','Стеклянный флакон и палочки — для дома, офиса и торгового зала.','assets/scene-wholesale-diffuser.jpg','Диффузор Whispy на прилавке магазина',1680,1260,'cover',None),
   ('Спреи для текстиля и воздуха','Флакон с распылителем для одежды, постельного белья и помещений.','assets/dir-wholesale-spray.jpg','Спрей Whispy на полке магазина одежды',1680,1260,'cover',None),
   ('Ароматизаторы для автомобиля','Подвесной флакон с деревянной крышкой в индивидуальной коробке.','assets/customer-auto.jpg','Автомобильный ароматизатор Whispy Lemongrass в коробке',510,510,'contain',None),
   ('Аромасаше','Для шкафа, ящиков с бельём, дома и автомобиля.','assets/customer-sachet.jpg','Аромасаше Whispy в цветных мешочках',800,800,'contain',None),
  ]),
 dict(key='stoneglow', name='Stoneglow', full='', page='stoneglow.html', cls='stone',
  h1='Stoneglow оптом — свечи, диффузоры и аромамашины',
  title='Stoneglow оптом — свечи, диффузоры, аромамашины | АМЛкорп',
  desc='Британские ароматы для дома Stoneglow оптом: свечи, диффузоры, спреи для подушки, аромамасла, подарочные наборы и аромамашины. Каталог без регистрации.',
  pos='Британский бренд ароматов для дома. Свечи и диффузоры с палочками производятся в Великобритании; в линейке также спреи, масла, подарочные наборы и аромамашины.',
  summary='Свечи, диффузоры, наборы, аромамашины',
  facts=[('Происхождение','Великобритания'),('В нашем ассортименте','свечи, диффузоры, спреи для подушки, аромамасла, подарочные наборы, аромамашины')],
  hero=('assets/customer-candle.jpg','Свеча Stoneglow Harmony в стеклянном стакане и коробке',510,510,'contain'),
  cats=[
   ('Ароматические свечи','Свеча в цветном стеклянном стакане и подарочной коробке.','assets/customer-candle.jpg','Свеча Stoneglow Harmony в фирменной коробке',510,510,'contain',None),
   ('Диффузоры с палочками','Стеклянный флакон с палочками в коробке.','assets/customer-diffuser.jpg','Диффузор Stoneglow с палочками и коробкой',510,510,'contain',None),
   ('Спреи для подушки','Спреи Pillow Mist для подушки и постельного белья.','assets/customer-spray.jpg','Спрей для подушки Stoneglow Sleep Well',510,510,'contain',None),
   ('Аромамасла','Смеси эфирных масел во флаконах 10 мл.','assets/customer-aroma-oil.jpg','Смесь эфирных масел Stoneglow Wake-Up, 10 мл',1200,1200,'contain',None),
   ('Подарочные наборы','Готовые наборы одной ароматической линии в фирменной упаковке.','assets/customer-gift-set.jpg','Подарочный набор Stoneglow Wake-Up',510,510,'contain',None),
   ('Аромамашины','Ультразвуковые электродиффузоры с резервуаром 100 мл.','assets/stoneglow-diffuser-beige-main.jpg','Аромамашина Stoneglow бежевого цвета',1200,1200,'cover',[
      ('aromamashina-stoneglow-bezhevaya.html','Бежевая, в подарочной упаковке · арт. 70210','assets/stoneglow-diffuser-beige-main.jpg'),
      ('aromamashina-stoneglow-rozovaya.html','Розовая, с подсветкой · арт. 70008','assets/stoneglow-diffuser-pink-main.jpg')]),
  ]),
]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500&family=PT+Serif:wght@400;700&display=swap&subset=cyrillic">'
ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23365F57'/%3E%3Cpath d='M16 13h32v38H16z' fill='none' stroke='%23F7F8F5' stroke-width='2'/%3E%3C/svg%3E"

def head(title, desc, canonical, jsonld):
    robots = '\n  <meta name="robots" content="noindex, nofollow"><!-- preview-only -->' if PREVIEW else ''
    return f'''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)}</title>
  <meta name="description" content="{E(desc)}">{robots}
  <link rel="canonical" href="{canonical}">
  <meta name="theme-color" content="#F7F8F5">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="АМЛкорп">
  <meta property="og:locale" content="ru_RU">
  <meta property="og:title" content="{E(title)}">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="https://rozlive.ru/assets/og-cover.jpg">
  <link rel="icon" type="image/svg+xml" href="{ICON}">
  <script>document.documentElement.classList.add('has-js');</script>
  {FONTS}
  <link rel="stylesheet" href="catalog.css">
''' + ''.join(f'  <script type="application/ld+json">\n{json.dumps(j, ensure_ascii=False, indent=2)}\n  </script>\n' for j in jsonld) + '</head>\n'

def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}

def header(current):
    nav = [('wholesale.html','Каталог','catalog'),('wholesale.html#brands','Бренды','brands'),('private-label.html','СТМ',''),('fragrance.html','Ателье',''),('./#about','О компании','')]
    links = ''.join(f'<a href="{h}"' + (' aria-current="page"' if k==current else '') + f'>{t}</a>' for h,t,k in nav)
    flag = '\n  <div class="preview-flag" role="note">Превью на согласование. Ссылки на каталоги ещё не получены; отправка заявок в превью не работает.</div><!-- preview-only -->' if PREVIEW else ''
    return f'''<body class="worlds" id="top">
  <a class="skip-link" href="#main">Перейти к содержанию</a>{flag}
  <header class="w-header">
    <a class="w-wordmark" href="./"><span>АМЛкорп</span><small>ароматический дом</small></a>
    <button class="menu-button" type="button" aria-expanded="false" aria-controls="main-menu"><span></span><span></span><b>Меню</b></button>
    <nav class="w-nav main-nav" id="main-menu" aria-label="Основная навигация">{links}</nav>
    <a class="w-contact" href="#contacts">Контакты</a>
  </header>
'''

def cat_marker(key):
    return f'<!-- catalog:{key}:start --><!-- catalog:{key}:end -->'

CONTACTS = '''  <section class="w-section w-contacts" id="contacts" aria-labelledby="contacts-title">
    <div>
      <h2 id="contacts-title">Контакты оптового отдела</h2>
      <p class="w-lead">Пришлём оптовые цены, наличие и минимальную партию по выбранному бренду.</p>
      <div id="request"><button class="btn btn-primary" type="button" data-open-inquiry data-interest="{interest}">Запросить оптовые условия</button></div>
    </div>
    <dl>
      <dt>Адрес</dt><dd><address>г. Москва, Каширское шоссе, д. 122</address></dd>
      <dt>Телефон</dt><dd><a href="tel:+79150070089">+7 (915) 007-00-89</a></dd>
      <dt>Почта</dt><dd><a href="mailto:info@opt-aroma.ru">info@opt-aroma.ru</a></dd>
      <dt>WhatsApp</dt><dd><a href="https://wa.me/79264103141" target="_blank" rel="noopener noreferrer">+7 (926) 410-31-41</a></dd>
    </dl>
  </section>
'''

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def footer():
    return f'''  <footer class="w-footer">
    <a class="w-wordmark" href="./"><span>АМЛкорп</span><small>ароматический дом</small></a>
    <nav aria-label="Бренды"><a href="saf.html">SAF</a><a href="whispy.html">Whispy</a><a href="stoneglow.html">Stoneglow</a><a href="private-label.html">СТМ</a></nav>
    <p>Цены, наличие и минимальная партия — по запросу. Онлайн-оплаты на сайте нет.</p>
    <a class="to-top" href="#top">Наверх</a>
  </footer>
  <a class="back-to-top" href="#top" aria-label="Наверх" hidden>{ARROW}</a>
  <script src="app.js"></script>
  <script src="catalog.js"></script>
</body>
</html>
'''

def img(src, alt, w, h, fit, lazy=True, extra=''):
    c = ' class="fit-contain"' if fit=='contain' else ''
    return f'<img src="{src}" alt="{E(alt)}" width="{w}" height="{h}"{c}{" loading=\"lazy\"" if lazy else ""} decoding="async"{extra}>'

STEPS = '''      <ol class="steps">
        <li><h3>Посмотрите каталог</h3><p>Каталоги брендов открываются без регистрации и заявки.</p></li>
        <li><h3>Запросите условия</h3><p>Укажите бренд, категории и формат бизнеса — магазин, площадку или корпоративный заказ.</p></li>
        <li><h3>Получите предложение</h3><p>Менеджер пришлёт цены, наличие и минимальную партию и согласует поставку.</p></li>
      </ol>
'''

def spread(b):
    k = b['key']
    figs, items = [], []
    for i,(t,txt,src,alt,w,h,fit,prods) in enumerate(b['cats']):
        figs.append(f'<figure data-scene="{i}"' + (' class="is-active"' if i==0 else '') + f'>{img(src,alt,w,h,fit,lazy=i>0)}</figure>')
        extra=''
        if prods:
            extra = '<div class="cat-links">' + ''.join(f'<a href="{u}">{E(n)}</a>' for u,n,_ in prods) + '</div>'
        cid = ' id="goods"' if prods else ''
        items.append(f'''          <li class="cat" data-cat="{i}"{cid}>
            <figure class="cat-photo">{img(src,alt,w,h,fit)}</figure>
            <h3>{E(t)}</h3>
            <p>{E(txt)}</p>{extra}
          </li>''')
    sub = f'<small>{E(b["full"])}</small>' if b['full'] else ''
    dark = ' on-dark' if k=='stoneglow' else ''
    return f'''    <section class="spread spread-{b['cls']}{dark}" id="{k}" data-spread="{k}" aria-labelledby="{k}-title">
      <div class="spread-head">
        <h2 id="{k}-title">{E(b['name'])}{sub}</h2>
        <p class="spread-pos">{E(b['pos'])}</p>
      </div>
      <div class="stage" aria-hidden="true"><div class="stage-frame">{''.join(figs)}</div></div>
      <div class="spread-body">
        <ul class="cats" aria-label="Категории {E(b['name'])}">
{chr(10).join(items)}
        </ul>
      </div>
      <div class="spread-actions">
        <a class="btn btn-quiet" href="{b['page']}">Смотреть коллекции {E(b['name'])}</a>
        <button class="btn btn-primary" type="button" data-open-inquiry data-interest="Оптовые условия: {E(b['name'])}">Запросить оптовые условия</button>
        {cat_marker(k)}
      </div>
    </section>
'''

def wholesale():
    url='https://rozlive.ru/wholesale.html'
    ld=[{"@context":"https://schema.org","@type":"CollectionPage","name":"Готовая аромапродукция оптом","url":url,
         "description":"Оптовый каталог брендов SAF, Whispy и Stoneglow.",
         "hasPart":[{"@type":"WebPage","name":f"{b['name']} оптом","url":f"https://rozlive.ru/{b['page']}"} for b in BRANDS]},
        crumbs_ld([('Главная','https://rozlive.ru/'),('Каталог оптом',url)])]
    idx=''.join(f'''        <li>
          <a class="w-index-brand" href="#{b['key']}">{E(b['name'])}</a>
          <p>{E(b['summary'])}</p>
          <span class="w-index-cat">{cat_marker(b['key'])}</span>
        </li>
''' for b in BRANDS)
    s = head('Аромапродукция оптом — SAF, Whispy, Stoneglow | АМЛкорп',
             'Готовая аромапродукция оптом: мыло SAF, диффузоры и спреи Whispy, свечи и аромамашины Stoneglow. Каталоги без регистрации, оптовые условия по запросу.',
             url, ld)
    s += header('catalog')
    s += '''  <nav class="crumbs" aria-label="Хлебные крошки"><a href="./">Главная</a><span aria-hidden="true">/</span><span aria-current="page">Каталог оптом</span></nav>
  <main id="main">
    <section class="w-intro" id="catalog" aria-labelledby="page-title">
      <div>
        <h1 id="page-title">Готовая аромапродукция оптом</h1>
        <p class="w-lead">Три бренда для розницы и бизнеса: флорентийское мыло SAF, ароматы для дома и автомобиля Whispy, британские свечи и диффузоры Stoneglow. Цены, наличие и минимальная партия — по запросу.</p>
        <div class="w-intro-actions">
          <button class="btn btn-primary" type="button" data-open-inquiry data-interest="Оптовые условия">Запросить оптовые условия</button>
          <a class="btn btn-quiet" href="#how-to-order">Как заказать</a>
        </div>
      </div>
      <div>
        <ul class="w-index" aria-label="Бренды и каталоги">
''' + idx + '''        </ul>
        <p class="w-index-note">Каталоги открываются без регистрации, телефона и заявки.</p>
      </div>
    </section>
    <nav class="brandbar" aria-label="Бренды каталога">
      <a href="#saf" data-brand="saf">SAF</a><a href="#whispy" data-brand="whispy">Whispy</a><a href="#stoneglow" data-brand="stoneglow">Stoneglow</a>
      <button class="btn btn-primary" type="button" data-open-inquiry data-interest="Оптовые условия"><span>Запросить <span class="bb-long">оптовые </span>условия</span></button>
    </nav>
    <div id="brands">
''' + ''.join(spread(b) for b in BRANDS) + '''    </div>
    <section class="w-section" id="how-to-order" aria-labelledby="order-title">
      <h2 id="order-title">Как оформить оптовый заказ</h2>
      <p>Это оптовый каталог, а не интернет-магазин: корзины и онлайн-оплаты нет. Предложение готовит менеджер под ваш объём.</p>
''' + STEPS + '''      <p>Нужна продукция под собственной маркой? Форматы и порядок работы — на странице <a href="private-label.html">производства СТМ</a>.</p>
    </section>
''' + CONTACTS.format(interest='Оптовые условия') + '  </main>\n' + footer()
    return s

FAQ = lambda b: [
 ('Как узнать оптовые цены на '+b['name']+'?','Отправьте запрос оптовых условий: менеджер пришлёт цены, наличие и минимальную партию. На сайте цены не публикуются.'),
 ('Нужна ли регистрация, чтобы скачать каталог?','Нет. Каталог открывается без регистрации, телефона и заявки.'),
 ('Можно ли оплатить заказ на сайте?','Нет, онлайн-оплаты на сайте нет. Условия оплаты и поставки согласует менеджер.'),
]

def brand_page(b):
    url=f"https://rozlive.ru/{b['page']}"
    ld=[{"@context":"https://schema.org","@type":"WebPage","name":b['h1'],"url":url,"description":b['desc'],"about":{"@type":"Brand","name":b['name']}},
        crumbs_ld([('Главная','https://rozlive.ru/'),('Каталог оптом','https://rozlive.ru/wholesale.html'),(b['name'],url)])]
    s = head(b['title'], b['desc'], url, ld) + header('brands')
    hs,ha,hw,hh,hf = b['hero']
    facts=''.join(f'<dt>{E(a)}</dt><dd>{E(c)}</dd>' for a,c in b['facts'])
    dark = ' on-dark' if b['key']=='stoneglow' else ''
    cats=[]
    n=len(b['cats'])
    for i,(t,txt,src,alt,w,h,fit,prods) in enumerate(b['cats']):
        size = 'is-half' if n<=2 else ('is-wide' if (i==0 and n in (4,)) or (i==n-1 and prods) else '')
        if n==4 and i in (0,): size='is-wide'
        if n==4 and i==1: size=''
        if n==4 and i in (2,3): size='is-half'
        pl=''
        if prods:
            pl='<div class="b-products">'+''.join(f'<a href="{u}">{img(p,"",1200,1200,"cover")}<span>{E(nm)}</span></a>' for u,nm,p in prods)+'</div>'
        gid = ' id="goods"' if prods else ''
        cats.append(f'''        <li class="b-cat {size}"{gid}>
          <figure>{img(src,alt,w,h,fit)}</figure>
          <div><h3>{E(t)}</h3><p>{E(txt)}</p>{pl}</div>
        </li>''')
    others=''.join(f'<a href="{o["page"]}">{E(o["name"])}</a>' for o in BRANDS if o is not b)
    faq=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in FAQ(b))
    stm = '' if b['key']!='whispy' else '\n      <p>Те же форматы можно выпустить под вашей маркой — подробности на странице <a href="private-label.html">производства СТМ</a>.</p>'
    s += f'''  <nav class="crumbs" aria-label="Хлебные крошки"><a href="./">Главная</a><span aria-hidden="true">/</span><a href="wholesale.html">Каталог оптом</a><span aria-hidden="true">/</span><span aria-current="page">{E(b['name'])}</span></nav>
  <main id="main">
    <section class="b-hero scene-{b['cls']}{dark}" aria-labelledby="page-title">
      <div>
        <h1 id="page-title">{E(b['h1'])}</h1>
        <p class="w-lead">{E(b['pos'])}</p>
        <dl class="b-facts">{facts}</dl>
        <div class="w-intro-actions">
          <button class="btn btn-primary" type="button" data-open-inquiry data-interest="Оптовые условия: {E(b['name'])}">Запросить оптовые условия</button>
          {cat_marker(b['key'])}
        </div>
      </div>
      <figure>{img(hs,ha,hw,hh,hf,lazy=False, extra=' fetchpriority="high"')}</figure>
    </section>
    <section class="w-section" id="collections" aria-labelledby="cats-title">
      <h2 id="cats-title">Категории {E(b['name'])} в оптовом ассортименте</h2>
      <p>Показаны категории, подтверждённые поставщиком. Полный перечень коллекций, ароматов и объёмов — в каталоге {E(b['name'])}.</p>{stm}
      <ul class="b-cats">
{chr(10).join(cats)}
      </ul>
    </section>
    <section class="w-section" id="how-to-order" aria-labelledby="order-title">
      <h2 id="order-title">Как заказать {E(b['name'])} оптом</h2>
{STEPS}      <div class="b-faq">{faq}</div>
      <div class="b-other"><span>Другие бренды каталога:</span>{others}<a href="wholesale.html">Весь каталог</a></div>
    </section>
''' + CONTACTS.format(interest='Оптовые условия: '+E(b['name'])) + '  </main>\n' + footer()
    return s

(site/'wholesale.html').write_text(wholesale(), encoding='utf-8')
for b in BRANDS:
    (site/b['page']).write_text(brand_page(b), encoding='utf-8')
print('ok')
