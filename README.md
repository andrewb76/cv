# Андрей Бутов — портфолио и резюме

Сайт-портфолио Backend Team Lead / Senior Backend Engineer: резюме с переключателем RU/EN и интерактивный «Атлас проектов» — 48 проектов с 1994 года с фильтрами по годам и облаком технологий.

**Live:** https://andrewb76.github.io/cv/
**Атлас проектов:** https://andrewb76.github.io/cv/projects

## Стек

- Vite + Vue 3 + TypeScript + vue-router
- `d3-cloud` для облака технологий
- Чистый CSS с CSS-переменными, шрифт Raleway (локально)
- Генерация данных из YAML-снимка (`scripts/sync_data.py`)

## Структура

```
content/              снимок данных профиля (profile.yaml, projects.yaml, media.yaml)
  profile.yaml        копия profile/base/profile.yaml
  projects.yaml       копия profile/base/projects.yaml
  media.yaml          скриншоты, флаги, короткие названия, избранные проекты
public/
  cv/                 PDF-резюме для скачивания
  img/avatar.jpg      аватар
  img/cert/           сертификаты
  img/icons/          иконки технологий (SVG)
  img/screens/        скриншоты проектов
scripts/sync_data.py  сборка src/data/site.json из content/*.yaml
src/
  data/site.json      сгенерированные данные (коммитятся)
  views/CvView.vue    главная страница: резюме
  views/ProjectsView.vue  атлас проектов
  components/         карточки проектов, модалки, облако технологий
  i18n.ts             переключение RU/EN
  style.css           стили
```

## Локальный запуск

Требуется Node.js 20+ и Python 3 с PyYAML (для обновления данных).

```sh
npm install
npm run sync     # пересобрать src/data/site.json из content/*.yaml
npm run dev      # http://localhost:5173/cv/
npm run build    # продакшен-сборка в dist/
npm run preview  # предпросмотр сборки на /cv/
```

## Данные

Единственный источник фактов — `profile/base/` в рабочем пространстве:

1. Скопировать актуальные `profile.yaml` и `projects.yaml` в `content/`.
2. При необходимости поправить `content/media.yaml` (скриншоты/флаги/избранное).
3. Выполнить `npm run sync` — скрипт соберёт `src/data/site.json`.

`sync_data.py` не публикует служебные заметки из рабочей базы (`уточнить…`, `восстановить описание…`) и объединяет дублирующиеся записи опыта (OUP / «Агровнедрение»).

## Деплой

GitHub Actions (`.github/workflows/deploy.yml`) собирает сайт при пуше в `master` и публикует `dist/` в GitHub Pages. Для history-роутинга `dist/index.html` копируется в `dist/projects/index.html` (прямой адрес `/cv/projects` отдаётся с кодом 200) и в `dist/404.html` (fallback для остальных путей).

## Ветки

- `master` — актуальная версия на Vite + Vue 3 + TypeScript.
- `legacy-v1` — прежняя версия на Vue CLI (сохранена без изменений).

## Лицензия

MIT (см. `LICENSE`).
