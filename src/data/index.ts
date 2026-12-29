import raw from './site.json'
import type { Project, SiteData, Technology } from '@/types'

export const site = raw as unknown as SiteData

export const projectByKey = new Map<string, Project>(
  site.projects.map((project) => [project.key, project]),
)

export const technologyList: Technology[] = Object.values(site.technologies)

export const featuredProjects = site.projects.filter((project) => project.featured)

export const projectsNewestFirst = [...site.projects].sort(
  (a, b) => (b.toYear ?? 9999) - (a.toYear ?? 9999) || b.fromYear - a.fromYear,
)

export const countryFlags: Record<string, string> = {
  ru: '🇷🇺',
  ua: '🇺🇦',
  us: '🇺🇸',
  de: '🇩🇪',
  dm: '🇩🇪',
  by: '🇧🇾',
  en: '🇬🇧',
}
