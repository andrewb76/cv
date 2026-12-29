<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { site, technologyList, countryFlags } from '@/data'
import { useI18n } from '@/i18n'
import type { Project } from '@/types'
import ProjectCard from '@/components/ProjectCard.vue'
import ProjectModal from '@/components/ProjectModal.vue'
import TechCloud, { type CloudWord } from '@/components/TechCloud.vue'

const { locale, t } = useI18n()
const route = useRoute()
const router = useRouter()

const currentYear = new Date().getFullYear()
const minYear = site.years[0]
const maxYear = Math.max(currentYear, site.years[site.years.length - 1])

function readQuery() {
  const y = Number(route.query.year)
  const tech = typeof route.query.tech === 'string' ? route.query.tech : null
  return {
    year: Number.isFinite(y) && y >= minYear && y <= maxYear && route.query.year ? y : null,
    tech: tech && site.technologies[tech] ? tech : null,
  }
}

const initial = readQuery()
const selectedYear = ref<number | null>(initial.year)
const selectedTech = ref<string | null>(initial.tech)
const showAllTech = ref(false)
const modal = ref<{ list: Project[]; key: string } | null>(null)

watch([selectedYear, selectedTech], () => {
  const query: Record<string, string> = {}
  if (selectedYear.value) query.year = String(selectedYear.value)
  if (selectedTech.value) query.tech = selectedTech.value
  router.replace({ path: '/projects', query })
})

function coversYear(project: Project, year: number): boolean {
  const start = project.fromYear
  const end = project.toYear ?? currentYear
  return year >= start && year <= end
}

function toggleYear(year: number) {
  const hasTech = selectedTech.value
    ? site.projects.some((p) => p.stack.includes(selectedTech.value as string) && coversYear(p, year))
    : true
  if (selectedTech.value && !hasTech) return
  selectedYear.value = selectedYear.value === year ? null : year
}

function toggleTech(tag: string) {
  selectedTech.value = selectedTech.value === tag ? null : tag
}

function resetFilters() {
  selectedYear.value = null
  selectedTech.value = null
}

const techFiltered = computed(() =>
  selectedTech.value
    ? site.projects.filter((p) => p.stack.includes(selectedTech.value as string))
    : site.projects,
)

const filtered = computed(() => {
  let list = techFiltered.value
  if (selectedYear.value) {
    list = list.filter((p) => coversYear(p, selectedYear.value as number))
  }
  return [...list].sort((a, b) => b.fromYear - a.fromYear)
})

const yearsInfo = computed(() => {
  const years: number[] = []
  for (let y = minYear; y <= maxYear; y += 1) years.push(y)
  const counts = new Map<number, number>()
  for (const y of years) {
    counts.set(
      y,
      techFiltered.value.filter((p) => coversYear(p, y)).length,
    )
  }
  return years.map((year) => ({
    year,
    count: counts.get(year) || 0,
    empty: (counts.get(year) || 0) === 0,
  }))
})

const cloudWords = computed<CloudWord[]>(() => {
  const sourceProjects = selectedYear.value
    ? site.projects.filter((p) => coversYear(p, selectedYear.value as number))
    : techFiltered.value
  const counts = new Map<string, number>()
  for (const p of sourceProjects) {
    for (const tag of p.stack) {
      counts.set(tag, (counts.get(tag) || 0) + 1)
    }
  }
  // When a tech is selected, keep its count in context if not present
  let entries = [...counts.entries()].map(([tag, count]) => ({
    tag,
    label: site.technologies[tag]?.label || tag,
    count,
  }))
  entries.sort((a, b) => b.count - a.count || a.label.localeCompare(b.label))
  if (!selectedYear.value && !showAllTech.value) {
    entries = entries.slice(0, 42)
    if (selectedTech.value && !entries.some((e) => e.tag === selectedTech.value)) {
      entries.push({
        tag: selectedTech.value,
        label: site.technologies[selectedTech.value]?.label || selectedTech.value,
        count: site.technologies[selectedTech.value]?.count || 1,
      })
    }
  }
  return entries.map((e) => ({
    ...e,
    active: e.tag === selectedTech.value,
    dimmed: selectedTech.value ? e.tag !== selectedTech.value : false,
  }))
})

const totalCount = site.projects.length
const shownCount = computed(() => filtered.value.length)

function openProject(project: Project) {
  modal.value = { list: filtered.value, key: project.key }
}

const selectedTechLabel = computed(() =>
  selectedTech.value ? site.technologies[selectedTech.value]?.label || selectedTech.value : '',
)
</script>

<template>
  <div class="explorer-page">
    <div class="container">
      <section class="explorer-hero">
        <h1>{{ t('explorerTitle') }}</h1>
        <p>{{ t('explorerLead') }}</p>
        <div class="explorer-status">
          <span>
            {{ t('showProjects') }} <strong>{{ shownCount }}</strong> {{ t('of') }}
            <strong>{{ totalCount }}</strong>
          </span>
          <span v-if="selectedYear" class="explorer-pill">{{ selectedYear }}</span>
          <span v-if="selectedTech" class="explorer-pill">{{ selectedTechLabel }}</span>
          <button
            v-if="selectedYear || selectedTech"
            type="button"
            class="explorer-reset"
            @click="resetFilters"
          >
            {{ t('resetFilters') }} ✕
          </button>
        </div>
      </section>

      <!-- YEARS -->
      <section class="explorer-panel">
        <div class="explorer-panel__head">
          <h2 class="explorer-panel__title">{{ t('years') }}</h2>
          <span class="explorer-panel__hint">{{ minYear }} — {{ maxYear }}</span>
        </div>
        <div class="years-track">
          <button
            v-for="item in yearsInfo"
            :key="item.year"
            type="button"
            class="year-btn"
            :class="{
              'is-active': selectedYear === item.year,
              'is-related': !selectedTech || !item.empty,
              'is-empty': item.empty,
            }"
            :disabled="item.empty"
            :title="`${item.year}: ${item.count}`"
            @click="toggleYear(item.year)"
          >
            {{ item.year }}
          </button>
        </div>
      </section>

      <!-- TECH CLOUD -->
      <section class="explorer-panel">
        <div class="explorer-panel__head">
          <h2 class="explorer-panel__title">{{ t('technologies') }}</h2>
          <div style="display: flex; align-items: center; gap: 12px">
            <span class="explorer-panel__hint">
              {{ locale === 'ru' ? 'размер слова = число проектов' : 'word size = number of projects' }}
            </span>
            <button
              v-if="!selectedYear"
              type="button"
              class="explorer-reset"
              @click="showAllTech = !showAllTech"
            >
              {{ showAllTech ? (locale === 'ru' ? 'Топ-42' : 'Top 42') : t('showAll') }}
            </button>
          </div>
        </div>
        <TechCloud :words="cloudWords" @select="toggleTech" />
      </section>

      <!-- PROJECTS -->
      <section>
        <div v-if="filtered.length" class="explorer-grid">
          <ProjectCard
            v-for="project in filtered"
            :key="project.key"
            :project="project"
            @open="openProject(project)"
          />
        </div>
        <div v-else class="explorer-empty">
          <h3>{{ t('emptyTitle') }}</h3>
          <p>{{ t('emptyText') }}</p>
          <button type="button" class="explorer-reset" @click="resetFilters">{{ t('resetFilters') }}</button>
        </div>
      </section>
    </div>

    <ProjectModal
      v-if="modal"
      :key="`${modal.key}-${modal.list.length}`"
      :projects="modal.list"
      :start-key="modal.key"
      @close="modal = null"
    />
  </div>
</template>
