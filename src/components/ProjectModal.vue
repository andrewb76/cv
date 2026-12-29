<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import type { Project } from '@/types'
import { useI18n } from '@/i18n'
import { formatPeriod, screenUrl, monogramColor, initialLetters } from '@/lib/urls'
import TechChip from '@/components/TechChip.vue'

const props = defineProps<{
  projects: Project[]
  startKey: string
}>()
const emit = defineEmits<{ (e: 'close'): void }>()

const { locale, t } = useI18n()
const startIndex = Math.max(0, props.projects.findIndex((p) => p.key === props.startKey))
const index = ref(startIndex)
const screenIndex = ref(0)

const project = computed(() => props.projects[index.value] || props.projects[0])
const period = computed(() =>
  project.value ? formatPeriod(project.value.from, project.value.to, locale.value, project.value.current) : '',
)

function prev() {
  index.value = (index.value - 1 + props.projects.length) % props.projects.length
  screenIndex.value = 0
}

function next() {
  index.value = (index.value + 1) % props.projects.length
  screenIndex.value = 0
}

function onKey(event: KeyboardEvent) {
  if (event.key === 'Escape') emit('close')
  else if (event.key === 'ArrowLeft') prev()
  else if (event.key === 'ArrowRight') next()
}

onMounted(() => {
  document.addEventListener('keydown', onKey)
  document.body.style.overflow = 'hidden'
})

onBeforeUnmount(() => {
  document.removeEventListener('keydown', onKey)
  document.body.style.overflow = ''
})
</script>

<template>
  <Teleport to="body">
    <div v-if="project" class="modal-overlay" @click.self="emit('close')">
      <div class="modal-box" role="dialog" aria-modal="true" :aria-label="project.title[locale]">
        <button class="modal-close" type="button" :aria-label="t('close')" @click="emit('close')">×</button>

        <div v-if="project.screens.length" class="project-modal__media">
          <img :src="screenUrl(project.screens[screenIndex] || project.screens[0])" :alt="project.title[locale]" />
        </div>
        <div v-else class="project-modal__media">
          <div class="project-card__placeholder" :style="{ background: monogramColor(project.key), width: '100%', height: '100%' }">
            <span class="project-card__initials">{{ initialLetters(project.short) }}</span>
            <span>{{ t('noScreenshot') }}</span>
          </div>
        </div>

        <div v-if="project.screens.length > 1" class="project-modal__screens">
          <button
            v-for="(screen, i) in project.screens"
            :key="screen"
            type="button"
            class="project-modal__thumb"
            :class="{ 'is-active': i === screenIndex }"
            @click="screenIndex = i"
          >
            <img :src="screenUrl(screen)" :alt="`${project.title[locale]} ${i + 1}`" />
          </button>
        </div>

        <div class="project-modal__body">
          <div class="project-modal__meta">
            <span>{{ project.group }}</span>
            <span>{{ period }}</span>
          </div>
          <h2 class="project-modal__title">{{ project.title[locale] }}</h2>
          <p class="project-modal__desc">{{ project.description[locale] }}</p>

          <div v-if="project.stack.length" style="margin-bottom: 14px">
            <div class="skill-group__title">{{ t('stack') }}</div>
            <div class="chips">
              <TechChip v-for="tag in project.stack" :key="tag" :tag="tag" />
            </div>
          </div>

          <a v-if="project.url" :href="project.url" target="_blank" rel="noopener" class="btn btn--primary">
            {{ t('openLink') }} ↗
          </a>
        </div>

        <div class="modal-nav">
          <button class="modal-nav__btn" type="button" @click="prev">← {{ t('prev') }}</button>
          <span class="modal-nav__counter">{{ index + 1 }} / {{ projects.length }}</span>
          <button class="modal-nav__btn" type="button" @click="next">{{ t('next') }} →</button>
        </div>
      </div>
    </div>
  </Teleport>
</template>
