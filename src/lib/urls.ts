export function withBase(path: string): string {
  const base = import.meta.env.BASE_URL || '/'
  return `${base.replace(/\/$/, '')}/${path.replace(/^\//, '')}`
}

export function iconUrl(file: string | null | undefined): string | null {
  return file ? withBase(`img/icons/${file}`) : null
}

export function screenUrl(file: string): string {
  return withBase(`img/screens/${file}`)
}

export function certImageUrl(file: string): string {
  return withBase(`img/cert/${file}`)
}

export function formatMonth(value: string | null | undefined, locale: 'ru' | 'en'): string {
  if (!value) return ''
  const [year, month] = value.split('-')
  if (!month) return year
  const date = new Date(Number(year), Number(month) - 1, 1)
  return date.toLocaleDateString(locale === 'ru' ? 'ru-RU' : 'en-US', {
    month: 'short',
    year: 'numeric',
  })
}

export function formatDate(value: string | null | undefined, locale: 'ru' | 'en'): string {
  if (!value) return ''
  const parts = value.split('-')
  if (parts.length < 3) return formatMonth(value, locale)
  const date = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]))
  return date.toLocaleDateString(locale === 'ru' ? 'ru-RU' : 'en-US', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
  })
}

export function formatPeriod(
  start: string | null,
  end: string | null,
  locale: 'ru' | 'en',
  current = false,
): string {
  const from = start ? formatMonth(start, locale) : ''
  const to = end ? formatMonth(end, locale) : current ? (locale === 'ru' ? 'наст. время' : 'present') : ''
  if (from && to) return `${from} — ${to}`
  if (from) return `${from} — ${to}`
  if (to) return `до ${to}`
  return ''
}

export function initialLetters(text: string): string {
  const words = text.trim().split(/\s+/).filter(Boolean)
  if (!words.length) return '?'
  if (words.length === 1) return words[0].slice(0, 2).toUpperCase()
  return (words[0][0] + words[1][0]).toUpperCase()
}

export function monogramColor(seed: string): string {
  let hash = 0
  for (let i = 0; i < seed.length; i += 1) {
    hash = (hash * 31 + seed.charCodeAt(i)) >>> 0
  }
  const palette = [
    ['#312e81', '#4f46e5'],
    ['#134e4a', '#0d9488'],
    ['#581c87', '#9333ea'],
    ['#7c2d12', '#ea580c'],
    ['#0c4a6e', '#0284c7'],
    ['#3f6212', '#65a30d'],
    ['#831843', '#db2777'],
  ]
  const [a, b] = palette[hash % palette.length]
  return `linear-gradient(135deg, ${a}, ${b})`
}
