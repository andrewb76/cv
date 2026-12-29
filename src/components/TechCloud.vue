<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import CloudLayout from 'd3-cloud'

export interface CloudWord {
  tag: string
  label: string
  count: number
  active: boolean
  dimmed: boolean
}

interface PlacedWord {
  text: string
  tag: string
  x: number
  y: number
  size: number
  rotate: number
  font: string
  color: string
  active: boolean
  dimmed: boolean
  count: number
}

const props = defineProps<{ words: CloudWord[] }>()
const emit = defineEmits<{ (e: 'select', tag: string): void }>()

const wrapper = ref<HTMLDivElement | null>(null)
const width = ref(900)
const placed = ref<PlacedWord[]>([])
const box = ref({ x: 0, y: 0, w: 900, h: 330 })
let resizeObserver: ResizeObserver | null = null
let resizeTimer: number | undefined

const palette = ['#a5b4fc', '#93c5fd', '#7dd3fc', '#5eead4', '#c4b5fd', '#f9a8d4', '#fcd34d', '#86efac', '#fda4af', '#bfdbfe']

function hashColor(text: string): string {
  let hash = 0
  for (let i = 0; i < text.length; i += 1) hash = (hash * 33 + text.charCodeAt(i)) >>> 0
  return palette[hash % palette.length]
}

const layoutKey = computed(() => {
  const w = props.words
    .map((x) => `${x.tag}:${x.count}:${x.active}:${x.dimmed}`)
    .join('|')
  return `${Math.round(width.value)}|${w}`
})

function draw() {
  const items = props.words
  if (!items.length) {
    placed.value = []
    return
  }
  const w = Math.max(280, Math.round(width.value))
  const h = w < 640 ? 250 : 320
  const compact = w < 640
  const baseSize = compact ? 9 : 11
  const scale = compact ? 4.8 : 7.0
  const maxSize = compact ? 30 : 44

  try {
    const layout = new CloudLayout().size([w, h]).overflow(true)
    const prepared = items
      .map((item, index) => {
        const raw = Math.min(maxSize, baseSize + Math.sqrt(item.count) * scale)
        const size = Math.round(item.active ? raw + 2 : raw)
        const rotate = index % 7 === 0 ? -30 : index % 9 === 0 ? 30 : 0
        return { item, index, size, rotate }
      })
      .sort((a, b) => b.size - a.size)

    const words: PlacedWord[] = []
    for (const entry of prepared) {
      const sprite = layout.getSprite(entry.item.label, {
        datum: entry,
        font: 'Raleway, system-ui, sans-serif',
        weight: 700,
        size: entry.size,
        rotate: entry.rotate,
        padding: compact ? 1 : 2,
      })
      if (!sprite) continue
      const result = layout.place(sprite)
      if (!result) continue
      words.push({
        text: result.text,
        tag: entry.item.tag,
        x: result.x,
        y: result.y,
        size: result.size,
        rotate: result.rotate,
        font: result.font,
        color: hashColor(entry.item.tag),
        active: entry.item.active,
        dimmed: entry.item.dimmed,
        count: entry.item.count,
      })
    }

    placed.value = words
    const bounds = layout.bounds()
    if (bounds) {
      const pad = 10
      box.value = {
        x: bounds[0].x - pad,
        y: bounds[0].y - pad,
        w: Math.max(1, bounds[1].x - bounds[0].x + pad * 2),
        h: Math.max(1, bounds[1].y - bounds[0].y + pad * 2),
      }
    }
  } catch {
    // Fallback: plain clickable chips render when placed is empty
    placed.value = []
  }
}

function measure() {
  if (!wrapper.value) return
  const next = wrapper.value.clientWidth || 900
  if (Math.abs(next - width.value) > 8) {
    width.value = next
  }
}

function onResize() {
  window.clearTimeout(resizeTimer)
  resizeTimer = window.setTimeout(measure, 120)
}

onMounted(async () => {
  await nextTick()
  measure()
  draw()
  if (typeof document !== 'undefined' && document.fonts?.ready) {
    document.fonts.ready.then(() => nextTick(draw))
  }
  if (typeof ResizeObserver !== 'undefined' && wrapper.value) {
    resizeObserver = new ResizeObserver(onResize)
    resizeObserver.observe(wrapper.value)
  } else {
    window.addEventListener('resize', onResize)
  }
})

onBeforeUnmount(() => {
  resizeObserver?.disconnect()
  window.removeEventListener('resize', onResize)
  window.clearTimeout(resizeTimer)
})

watch(layoutKey, () => {
  nextTick(draw)
})
</script>

<template>
  <div ref="wrapper" class="tech-cloud">
    <svg
      v-if="placed.length"
      :viewBox="`${box.x} ${box.y} ${box.w} ${box.h}`"
      preserveAspectRatio="xMidYMid meet"
      role="img"
      :aria-label="`Technology cloud: ${words.length} technologies`"
    >
      <text
        v-for="word in placed"
        :key="word.tag"
        class="tech-cloud__word"
        :class="{ 'is-active': word.active }"
        :transform="`translate(${word.x},${word.y}) rotate(${word.rotate})`"
        :font-size="`${word.size}px`"
        :font-family="word.font"
        font-weight="700"
        text-anchor="middle"
        :fill="word.color"
        :opacity="word.active ? 1 : word.dimmed ? 0.22 : 0.78"
        tabindex="0"
        role="button"
        :aria-label="`${word.text} — ${word.count}`"
        @click="emit('select', word.tag)"
        @keydown.enter.prevent="emit('select', word.tag)"
        @keydown.space.prevent="emit('select', word.tag)"
      >
        <title>{{ word.text }} · {{ word.count }}</title>
        {{ word.text }}
      </text>
    </svg>
    <div v-else class="chips" style="justify-content: center; padding: 18px">
      <button
        v-for="word in words"
        :key="word.tag"
        type="button"
        class="chip"
        :class="{ 'chip--muted': word.dimmed }"
        @click="emit('select', word.tag)"
      >
        {{ word.label }} · {{ word.count }}
      </button>
    </div>
  </div>
</template>
