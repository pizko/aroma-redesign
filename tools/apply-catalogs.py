#!/usr/bin/env python3
"""Вставляет ссылки на каталоги из data/catalogs.json во все HTML-страницы.

Метки в HTML: <!-- catalog:KEY:start -->…<!-- catalog:KEY:end -->
Запуск из корня сайта: python3 tools/apply-catalogs.py [--check]
"""
import html, json, pathlib, re, sys
from urllib.parse import urlparse

root = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((root / 'data' / 'catalogs.json').read_text(encoding='utf-8'))
items = {c['key']: c for c in cfg['catalogs']}


def render(c):
    brand = html.escape(c['brand'])
    url = c.get('url')
    if not url:
        return (f'<span class="cat-state" data-catalog-state="pending">'
                f'Каталог {brand} готовится — ссылка появится здесь</span>')
    parsed = urlparse(url)
    if parsed.scheme != 'https' or not parsed.netloc:
        raise SystemExit(f'{c["key"]}: нужна полная https-ссылка, получено {url!r}')
    ver = f' <small>версия {html.escape(c["version"])}</small>' if c.get('version') else ''
    if c['type'] == 'pdf':
        label = f'Скачать каталог {brand}'
        hint = 'PDF'
    elif c['type'] == 'folder':
        label = f'Открыть папку с каталогами {brand}'
        hint = 'облачная папка, откроется в новой вкладке'
    else:
        raise SystemExit(f'{c["key"]}: type должен быть pdf или folder')
    return (f'<a class="cat-link" href="{html.escape(url)}" target="_blank" rel="noopener" '
            f'data-catalog-state="ready">{label}<span class="visually-hidden"> ({hint})</span></a>{ver}')


pattern = re.compile(r'(<!-- catalog:(\w+):start -->)(.*?)(<!-- catalog:\2:end -->)', re.S)
check = '--check' in sys.argv
changed, pending = [], set()
for page in sorted(root.glob('*.html')):
    text = page.read_text(encoding='utf-8')
    def sub(m):
        key = m.group(2)
        if key not in items:
            raise SystemExit(f'{page.name}: неизвестный каталог {key}')
        if not items[key].get('url'):
            pending.add(key)
        return m.group(1) + render(items[key]) + m.group(4)
    new = pattern.sub(sub, text)
    if new != text:
        changed.append(page.name)
        if not check:
            page.write_text(new, encoding='utf-8')
print(('Требуют обновления: ' if check else 'Обновлены: ') + (', '.join(changed) or 'нет'))
print('Без ссылки: ' + (', '.join(sorted(pending)) or 'нет'))
if check and changed:
    sys.exit(1)
