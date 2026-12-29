<script setup lang="ts">
import { computed } from 'vue'
import { iconUrl, monogramColor } from '@/lib/urls'

const props = withDefaults(
  defineProps<{
    label: string
    icon?: string | null
    size?: number
    seed?: string
  }>(),
  { icon: null, size: 22, seed: '' },
)

const url = computed(() => iconUrl(props.icon))
const letters = computed(() => {
  const src = props.label.trim()
  if (!src) return '?'
  const parts = src.split(/\s+/)
  if (parts.length > 1) return (parts[0][0] + parts[1][0]).toUpperCase()
  return src.slice(0, 2).toUpperCase()
})
const bg = computed(() => monogramColor(props.seed || props.label))
</script>

<template>
  <span
    v-if="url"
    class="icon-badge icon-badge--img"
    :style="{ width: `${size}px`, height: `${size}px` }"
  >
    <img :src="url" :alt="label" loading="lazy" />
  </span>
  <span
    v-else
    class="icon-badge icon-badge--mono"
    :style="{
      width: `${size}px`,
      height: `${size}px`,
      background: bg,
      fontSize: `${Math.max(8, size * 0.36)}px`,
    }"
    aria-hidden="true"
  >
    {{ letters }}
  </span>
</template>

<style scoped>
.icon-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: none;
  border-radius: 6px;
  overflow: hidden;
}

.icon-badge--img {
  background: #fff;
  border: 1px solid #e5e9f2;
}

.icon-badge--img img {
  width: 78%;
  height: 78%;
  object-fit: contain;
}

.icon-badge--mono {
  color: #fff;
  font-weight: 800;
  letter-spacing: 0.02em;
  line-height: 1;
}
</style>
