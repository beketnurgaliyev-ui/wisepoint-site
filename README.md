# wisepoint.kz

Статический сайт Wisepoint Advisory. GitHub Pages публикует папку `docs/` из ветки `main`.

- `src/pages/<язык>/*.html` — страницы: блок `<!--META {...} -->` и HTML основной части.
- `src/static/` — стили, скрипт, картинки, `CNAME`.
- `config.json` — контакты, меню, счетчики аналитики и коды подтверждения вебмастеров.
- `tools/i18n_data.py` — тексты казахской, английской и китайской главных страниц.

Сборка для публикации на домене: `python3 build.py --out docs`.
Сборка для временного адреса github.io: `python3 build.py --out docs --base /wisepoint-site --preview`
(все страницы закрыты от индексации, файл `CNAME` не создается).
После правки русской главной: `python3 tools/i18n_data.py`, затем сборка.
