import { computed, ref } from 'vue'
import type { Locale } from '@/types'

const stored = typeof localStorage !== 'undefined' ? localStorage.getItem('cv-locale') : null
export const locale = ref<Locale>(stored === 'en' ? 'en' : 'ru')
if (typeof document !== 'undefined') document.documentElement.lang = locale.value

export function setLocale(next: Locale) {
  locale.value = next
  if (typeof localStorage !== 'undefined') localStorage.setItem('cv-locale', next)
  if (typeof document !== 'undefined') document.documentElement.lang = next
}

const messages = {
  ru: {
    navCv: 'Резюме',
    navProjects: 'Атлас проектов',
    navGithub: 'GitHub',
    downloadCv: 'Скачать CV',
    cv: 'CV',
    projects: 'Проекты',
    experience: 'Опыт работы',
    ai: 'AI в работе',
    certifications: 'Сертификаты',
    skills: 'Навыки',
    education: 'Образование',
    languages: 'Языки',
    contacts: 'Контакты',
    summary: 'О себе',
    present: 'наст. время',
    current: 'текущее место',
    parallel: 'параллельно',
    allProjects: 'Атлас проектов',
    openAtlas: 'Смотреть все проекты в атласе',
    openProject: 'Подробнее',
    close: 'Закрыть',
    prev: 'Назад',
    next: 'Вперёд',
    openLink: 'Открыть сайт',
    openCert: 'Открыть сертификат',
    showAll: 'Показать все',
    featuredTitle: 'Избранные проекты',
    featuredNote: 'Полный каталог из 48 проектов — в интерактивном атласе с фильтрами по годам и технологиям.',
    stack: 'Стек',
    noScreenshot: 'Скриншот недоступен',
    heroCtaCv: 'Скачать резюме (PDF)',
    heroCtaProjects: 'Открыть атлас проектов',
    remote: 'удалённо',
    explorerTitle: 'Атлас проектов',
    explorerLead: '48 проектов с 1994 года. Выберите год или технологию — список проектов отфильтруется, а связанные годы и технологии подсветятся.',
    years: 'Годы',
    technologies: 'Технологии',
    showProjects: 'Показано',
    of: 'из',
    resetFilters: 'Сбросить фильтры',
    allYears: 'Все годы',
    allTech: 'Все технологии',
    emptyTitle: 'Ничего не найдено',
    emptyText: 'Попробуйте сбросить один из фильтров.',
    aboutLine: 'Симферополь · удалённо',
    builtFrom: 'Данные из базы профиля · собрано',
    sourceCode: 'Исходный код сайта',
    experienceMore: 'Подробнее',
    stackEmpty: 'Стек не указан',
  },
  en: {
    navCv: 'CV',
    navProjects: 'Project atlas',
    navGithub: 'GitHub',
    downloadCv: 'Download CV',
    cv: 'CV',
    projects: 'Projects',
    experience: 'Experience',
    ai: 'AI in practice',
    certifications: 'Certifications',
    skills: 'Skills',
    education: 'Education',
    languages: 'Languages',
    contacts: 'Contacts',
    summary: 'Summary',
    present: 'present',
    current: 'current role',
    parallel: 'parallel',
    allProjects: 'Project atlas',
    openAtlas: 'Browse all projects in the atlas',
    openProject: 'Details',
    close: 'Close',
    prev: 'Previous',
    next: 'Next',
    openLink: 'Visit website',
    openCert: 'Open certificate',
    showAll: 'Show all',
    featuredTitle: 'Selected projects',
    featuredNote: 'Full catalogue of 48 projects is available in the interactive atlas with filters by year and technology.',
    stack: 'Stack',
    noScreenshot: 'Screenshot not available',
    heroCtaCv: 'Download CV (PDF)',
    heroCtaProjects: 'Open project atlas',
    remote: 'remote',
    explorerTitle: 'Project atlas',
    explorerLead: '48 projects since 1994. Pick a year or a technology — the project list is filtered and related years and technologies are highlighted.',
    years: 'Years',
    technologies: 'Technologies',
    showProjects: 'Showing',
    of: 'of',
    resetFilters: 'Reset filters',
    allYears: 'All years',
    allTech: 'All technologies',
    emptyTitle: 'Nothing found',
    emptyText: 'Try resetting one of the filters.',
    aboutLine: 'Simferopol · remote',
    builtFrom: 'Data from the profile base · built',
    sourceCode: 'Source code',
    experienceMore: 'Details',
    stackEmpty: 'Stack not specified',
  },
} as const

type MessageKey = keyof (typeof messages)['ru']

export function useI18n() {
  const t = (key: MessageKey): string => messages[locale.value][key]
  const isRu = computed(() => locale.value === 'ru')
  return { locale, setLocale, t, isRu }
}
