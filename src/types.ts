export type Locale = 'ru' | 'en'

export interface Localized {
  ru: string
  en: string
}

export interface LocalizedList {
  ru: string[]
  en: string[]
}

export interface Project {
  key: string
  group: string
  title: Localized
  description: Localized
  stack: string[]
  from: string | null
  to: string | null
  fromYear: number
  toYear: number | null
  current: boolean
  url: string | null
  short: string
  country: string
  screens: string[]
  featured: boolean
  needsReview: boolean
}

export interface Technology {
  tag: string
  label: string
  count: number
  icon: string | null
}

export interface Experience {
  id: string
  tier: string
  company: { ru: string; en: string; url?: string | null }
  position: Localized
  location: string
  start: string | null
  end: string | null
  current: boolean
  parallel: boolean
  parallelNote: string
  url: string | null
  summary: Localized
  highlights: LocalizedList
  stack: string[]
}

export interface Certification {
  date: string
  issuer: string
  title: string
  url: string | null
  image: string | null
}

export interface SkillGroup {
  key: string
  title: Localized
  items: string[]
}

export interface Education {
  institution: Localized
  city: Localized
  faculty: Localized
  degree: Localized
  field: Localized
  start: number
  end: number
}

export interface SiteData {
  meta: {
    built: string
    projectsCount: number
    siteUrl: string
    source: string
  }
  identity: {
    name: Localized
    fullName: Localized
    location: Localized
    country: Localized
    remote: Localized
  }
  positioning: {
    headline: Localized
    summary: Localized
    primaryStack: string[]
  }
  contacts: {
    phone: string
    email: string
    telegram: string
    telegramLabel: string
    github: string
    githubLabel: string
    website: string
    portfolio: string
    download: string
  }
  languages: Localized[]
  ai: {
    summary: Localized
    tools: string[]
    production: string[]
    learningProjects: string[]
  }
  skills: SkillGroup[]
  education: Education[]
  experience: Experience[]
  certifications: Certification[]
  projects: Project[]
  technologies: Record<string, Technology>
  years: number[]
}
