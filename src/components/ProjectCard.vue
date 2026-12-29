<script setup lang="ts">
import { computed } from 'vue'
import type { Project } from '@/types'
import { useI18n } from '@/i18n'
import { screenUrl, monogramColor, initialLetters } from '@/lib/urls'
import { countryFlags } from '@/data'
import TechChip from '@/components/TechChip.vue'

const props = defineProps<{ project: Project }>()
const emit = defineEmits<{ (e: 'open'): void }>()

const { locale, t } = useI18n()

const period = computed(() => {
  const p = props.project
  const from = p.fromYear || ''
  const to = p.toYear ?? null
  if (p.current || to === null) return `${from} — ${t('present')}`
  if (to === p.fromYear) return `${from}`
  return `${from} — ${to}`
})

const flag = computed(() => countryFlags[props.project.country] || '')
const screen = computed(() => (props.project.screens[0] ? screenUrl(props.project.screens[0]) : null))
const bg = computed(() => monogramColor(props.project.key))
const visibleStack = computed(() => props.project.stack.slice(0, 4))
const restStack = computed(() => Math.max(0, props.project.stack.length - 4))
</script>

<template>
  <button class="project-card" type="button" @click="emit('open')">
    <div class="project-card__media">
      <img v-if="screen" :src="screen" :alt="project.title[locale]" loading="lazy" />
      <div v-else class="project-card__placeholder" :style="{ background: bg }">
        <span class="project-card__initials">{{ initialLetters(project.short) }}</span>
        <span>{{ period }}</span>
      </div>
      <span v-if="flag" class="project-card__flag" :title="project.country">{{ flag }}</span>
    </div>
    <div class="project-card__body">
      <div class="project-card__title">{{ project.title[locale] }}</div>
      <div class="project-card__meta">
        <span>{{ period }}</span>
        <span>·</span>
        <span>{{ project.group }}</span>
      </div>
      <p class="project-card__desc">{{ project.description[locale] }}</p>
      <div v-if="visibleStack.length" class="project-card__stack">
        <TechChip v-for="tag in visibleStack" :key="tag" :tag="tag" compact tone="muted" />
        <span v-if="restStack" class="chip chip--muted">+{{ restStack }}</span>
      </div>
      <span class="project-card__more">{{ t('openProject') }} →</span>
    </div>
  </button>
</template>
