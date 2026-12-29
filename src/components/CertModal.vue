<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import type { Certification } from '@/types'
import { useI18n } from '@/i18n'
import { certImageUrl, formatDate } from '@/lib/urls'

const props = defineProps<{
  certifications: Certification[]
  startIndex: number
}>()
const emit = defineEmits<{ (e: 'close'): void }>()

const { locale, t } = useI18n()
const index = ref(props.startIndex)
const cert = computed(() => props.certifications[index.value] || props.certifications[0])

function prev() {
  index.value = (index.value - 1 + props.certifications.length) % props.certifications.length
}
function next() {
  index.value = (index.value + 1) % props.certifications.length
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
    <div v-if="cert" class="modal-overlay" @click.self="emit('close')">
      <div class="modal-box" role="dialog" aria-modal="true" :aria-label="cert.title">
        <button class="modal-close" type="button" :aria-label="t('close')" @click="emit('close')">×</button>
        <div class="cert-modal__img">
          <img v-if="cert.image" :src="certImageUrl(cert.image)" :alt="cert.title" />
        </div>
        <div class="cert-modal__body">
          <div class="cert-card__issuer">{{ cert.issuer }}</div>
          <h2 class="cert-modal__title">{{ cert.title }}</h2>
          <div class="cert-card__date">{{ formatDate(cert.date, locale) }}</div>
          <a v-if="cert.url" :href="cert.url" target="_blank" rel="noopener" class="btn btn--primary" style="margin-top: 12px">
            {{ t('openCert') }} ↗
          </a>
        </div>
        <div class="modal-nav">
          <button class="modal-nav__btn" type="button" @click="prev">← {{ t('prev') }}</button>
          <span class="modal-nav__counter">{{ index + 1 }} / {{ certifications.length }}</span>
          <button class="modal-nav__btn" type="button" @click="next">{{ t('next') }} →</button>
        </div>
      </div>
    </div>
  </Teleport>
</template>
