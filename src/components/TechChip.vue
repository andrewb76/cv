<script setup lang="ts">
import { computed } from 'vue'
import { site } from '@/data'
import IconBadge from '@/components/IconBadge.vue'

const props = withDefaults(
  defineProps<{
    tag: string
    compact?: boolean
    tone?: 'default' | 'teal' | 'muted'
  }>(),
  { compact: false, tone: 'default' },
)

const tech = computed(() => site.technologies[props.tag])
const label = computed(() => tech.value?.label || props.tag)
const icon = computed(() => tech.value?.icon || null)
</script>

<template>
  <span class="chip" :class="`chip--${tone}`" :title="tag">
    <IconBadge v-if="!compact && icon" :label="label" :icon="icon" :size="15" />
    {{ label }}
  </span>
</template>
