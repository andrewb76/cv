<script setup lang="ts">
import { computed, ref } from 'vue'
import { site, projectsNewestFirst, featuredProjects } from '@/data'
import { useI18n } from '@/i18n'
import type { Project } from '@/types'
import {
  withBase,
  formatPeriod,
  formatDate,
  certImageUrl,
} from '@/lib/urls'
import ProjectCard from '@/components/ProjectCard.vue'
import ProjectModal from '@/components/ProjectModal.vue'
import CertModal from '@/components/CertModal.vue'
import TechChip from '@/components/TechChip.vue'

const { locale, t } = useI18n()

const featured = computed(() =>
  projectsNewestFirst.filter((project) => project.featured),
)

const projectModal = ref<{ list: Project[]; key: string } | null>(null)
const certModalIndex = ref<number | null>(null)

function openProject(project: Project, list: Project[]) {
  projectModal.value = { list, key: project.key }
}

const contactItems = computed(() => {
  const c = site.contacts
  return [
    { icon: '✉', label: c.email, href: `mailto:${c.email}` },
    { icon: '✈', label: c.telegramLabel, href: c.telegram },
    { icon: '⌥', label: c.githubLabel, href: c.github },
    { icon: '☎', label: c.phone, href: `tel:${c.phone.replace(/[^\d+]/g, '')}` },
  ]
})

const avatarUrl = withBase('img/avatar.jpg')
const cvUrl = withBase(site.contacts.download)
</script>

<template>
  <div class="cv-page">
    <div class="container">
      <!-- HERO -->
      <section class="hero">
        <div class="hero__avatar-wrap">
          <img class="hero__avatar" :src="avatarUrl" :alt="site.identity.name[locale]" />
        </div>
        <div>
          <div class="hero__eyebrow">{{ t('aboutLine') }}</div>
          <h1>{{ site.identity.name[locale] }}</h1>
          <div class="hero__headline">{{ site.positioning.headline[locale] }}</div>
          <div class="hero__meta">
            <span>📍 {{ site.identity.location[locale] }} · {{ site.identity.remote[locale] }}</span>
            <a :href="site.contacts.telegram" target="_blank" rel="noopener">{{ site.contacts.telegramLabel }}</a>
            <a :href="site.contacts.github" target="_blank" rel="noopener">{{ site.contacts.githubLabel }}</a>
            <a :href="`mailto:${site.contacts.email}`">{{ site.contacts.email }}</a>
          </div>
          <p class="hero__summary">{{ site.positioning.summary[locale] }}</p>
          <div class="hero__stack">
            <span v-for="item in site.positioning.primaryStack" :key="item">{{ item }}</span>
          </div>
          <div class="hero__actions">
            <a class="btn btn--primary" :href="cvUrl" target="_blank" rel="noopener">⬇ {{ t('heroCtaCv') }}</a>
            <router-link class="btn btn--ghost" to="/projects">{{ t('heroCtaProjects') }} →</router-link>
          </div>
        </div>
      </section>

      <!-- SKILLS -->
      <section id="skills" class="card" style="margin-top: 20px">
        <div class="section-head">
          <h2 class="card__title">{{ t('skills') }}</h2>
          <p class="section-note">
            {{ site.projects.length }} {{ locale === 'ru' ? 'проектов с 1994 года' : 'projects since 1994' }}
          </p>
        </div>
        <div class="skills-grid">
          <div v-for="group in site.skills" :key="group.key" class="skill-group">
            <div class="skill-group__title">{{ group.title[locale] }}</div>
            <div class="chips">
              <span
                v-for="item in group.items"
                :key="item"
                class="chip"
                :class="['backend', 'frontend', 'devops_and_cloud'].includes(group.key) ? '' : 'chip--teal'"
              >{{ item }}</span>
            </div>
          </div>
        </div>
      </section>

      <div class="cv-layout">
        <!-- SIDEBAR -->
        <aside class="cv-side">
          <section id="contacts" class="card">
            <h2 class="card__title">{{ t('contacts') }}</h2>
            <div class="contact-list">
              <div v-for="item in contactItems" :key="item.label" class="contact-list__row">
                <span class="contact-list__icon">{{ item.icon }}</span>
                <a :href="item.href" :target="item.href.startsWith('http') ? '_blank' : undefined" rel="noopener">
                  {{ item.label }}
                </a>
              </div>
            </div>
          </section>

          <section id="languages" class="card">
            <h2 class="card__title">{{ t('languages') }}</h2>
            <ul class="plain-list">
              <li v-for="lang in site.languages" :key="lang.en">{{ lang[locale] }}</li>
            </ul>
          </section>

          <section id="education" class="card">
            <h2 class="card__title">{{ t('education') }}</h2>
            <div v-for="ed in site.education" :key="ed.institution.ru" class="edu">
              <div class="edu__title">{{ ed.institution[locale] }}</div>
              <div class="edu__meta">{{ ed.faculty[locale] }}</div>
              <div class="edu__meta">{{ ed.degree[locale] }} · {{ ed.field[locale] }}</div>
              <div class="edu__meta">{{ ed.start }} — {{ ed.end }} · {{ ed.city[locale] }}</div>
            </div>
          </section>
        </aside>

        <!-- MAIN -->
        <div class="cv-main">
          <section id="ai" class="card ai-card">
            <h2 class="card__title">{{ t('ai') }}</h2>
            <p class="ai-card__summary">{{ site.ai.summary[locale] }}</p>
            <div class="ai-grid">
              <div>
                <h4>{{ locale === 'ru' ? 'В продакшене' : 'In production' }}</h4>
                <ul class="plain-list plain-list--bullets">
                  <li v-for="item in site.ai.production" :key="item">{{ item }}</li>
                </ul>
              </div>
              <div>
                <h4>{{ locale === 'ru' ? 'Изучение и инструменты' : 'Learning & tools' }}</h4>
                <ul class="plain-list plain-list--bullets">
                  <li v-for="item in site.ai.learningProjects" :key="item">{{ item }}</li>
                  <li v-for="item in site.ai.tools" :key="item">{{ item }}</li>
                </ul>
              </div>
            </div>
          </section>

          <section id="experience" class="card">
            <h2 class="card__title">{{ t('experience') }}</h2>
            <div class="timeline">
              <article
                v-for="job in site.experience"
                :key="job.id"
                class="job"
                :class="{ 'job--current': job.current }"
              >
                <div class="job__head">
                  <span class="job__position">{{ job.position[locale] }}</span>
                  <a
                    v-if="job.url"
                    class="job__company"
                    :href="job.url"
                    target="_blank"
                    rel="noopener"
                  >{{ job.company[locale] }} ↗</a>
                  <span v-else class="job__company">{{ job.company[locale] }}</span>
                  <span class="job__period">{{ formatPeriod(job.start, job.end, locale, job.current) }}</span>
                  <span class="job__badges">
                    <span v-if="job.current" class="badge badge--current">{{ t('current') }}</span>
                    <span v-if="job.parallel" class="badge badge--parallel" :title="job.parallelNote">
                      {{ t('parallel') }}
                    </span>
                  </span>
                </div>
                <p class="job__summary">{{ job.summary[locale] }}</p>
                <ul v-if="job.highlights[locale].length" class="job__list">
                  <li v-for="line in job.highlights[locale]" :key="line">{{ line }}</li>
                </ul>
                <div v-if="job.stack.length" class="chips">
                  <span v-for="item in job.stack" :key="item" class="chip chip--muted">{{ item }}</span>
                </div>
              </article>
            </div>
          </section>

          <section id="projects" class="card">
            <div class="section-head">
              <h2 class="card__title">{{ t('featuredTitle') }}</h2>
              <p class="section-note">{{ t('featuredNote') }}</p>
            </div>
            <div class="projects-grid">
              <ProjectCard
                v-for="project in featured"
                :key="project.key"
                :project="project"
                @open="openProject(project, featured)"
              />
            </div>
            <div style="margin-top: 16px; text-align: center">
              <router-link class="btn btn--light" to="/projects">
                {{ t('openAtlas') }} ({{ site.projects.length }}) →
              </router-link>
            </div>
          </section>
        </div>
      </div>

      <!-- CERTIFICATIONS -->
      <section id="certifications" class="card" style="margin-top: 20px">
        <div class="section-head">
          <h2 class="card__title">{{ t('certifications') }}</h2>
          <p class="section-note">
            {{ site.certifications.length }} · CodeSignal, freeCodeCamp, MongoDB University, Stepik {{ locale === 'ru' ? 'и др.' : '& more' }}
          </p>
        </div>
        <div class="certs-grid">
          <button
            v-for="(cert, index) in site.certifications"
            :key="`${cert.title}-${cert.date}`"
            type="button"
            class="cert-card"
            @click="certModalIndex = index"
          >
            <div v-if="cert.image" class="cert-card__img">
              <img :src="certImageUrl(cert.image)" :alt="cert.title" loading="lazy" />
            </div>
            <div class="cert-card__body">
              <span class="cert-card__issuer">{{ cert.issuer }}</span>
              <span class="cert-card__title">{{ cert.title }}</span>
              <span class="cert-card__date">{{ formatDate(cert.date, locale) }}</span>
            </div>
          </button>
        </div>
      </section>
    </div>

    <ProjectModal
      v-if="projectModal"
      :key="`${projectModal.key}-${projectModal.list.length}`"
      :projects="projectModal.list"
      :start-key="projectModal.key"
      @close="projectModal = null"
    />
    <CertModal
      v-if="certModalIndex !== null"
      :certifications="site.certifications"
      :start-index="certModalIndex"
      @close="certModalIndex = null"
    />
  </div>
</template>

<style scoped>
.skills-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
  gap: 14px 22px;
}
</style>
