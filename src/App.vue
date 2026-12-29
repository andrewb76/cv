<script setup lang="ts">
import { site } from '@/data'
import { useI18n } from '@/i18n'
import { withBase } from '@/lib/urls'

const { locale, setLocale, t } = useI18n()
const cvUrl = withBase(site.contacts.download)
</script>

<template>
  <header class="site-header">
    <div class="container site-header__inner">
      <router-link to="/" class="brand" aria-label="Home">
        <span class="brand__mark">АБ</span>
        <span class="brand__text">
          {{ locale === 'ru' ? 'Андрей Бутов' : 'Andrew Butov' }}
          <small>Backend Team Lead</small>
        </span>
      </router-link>

      <nav class="site-nav" aria-label="Main navigation">
        <router-link to="/" class="site-nav__link" exact-active-class="router-link-active">
          {{ t('navCv') }}
        </router-link>
        <router-link to="/projects" class="site-nav__link">
          {{ t('navProjects') }}
        </router-link>
        <a
          class="site-nav__link"
          :href="site.contacts.github"
          target="_blank"
          rel="noopener"
        >{{ t('navGithub') }} ↗</a>
        <a class="site-nav__link site-nav__link--download" :href="cvUrl" target="_blank" rel="noopener">
          {{ t('downloadCv') }}
        </a>
        <div class="locale-switch" role="group" aria-label="Language">
          <button type="button" :class="{ 'is-active': locale === 'ru' }" @click="setLocale('ru')">RU</button>
          <button type="button" :class="{ 'is-active': locale === 'en' }" @click="setLocale('en')">EN</button>
        </div>
      </nav>
    </div>
  </header>

  <router-view />

  <footer class="site-footer" style="background: #0b1020; border-color: rgba(148, 163, 184, 0.16); color: #8f9dbe">
    <div class="container site-footer__inner">
      <span>
        © {{ new Date().getFullYear() }} {{ site.identity.name[locale] }} ·
        {{ t('builtFrom') }} {{ site.meta.built }}
      </span>
      <span style="display: flex; gap: 16px; flex-wrap: wrap">
        <a :href="site.contacts.github" target="_blank" rel="noopener" style="color: #b9c5e0">
          {{ t('sourceCode') }} ↗
        </a>
        <a :href="`mailto:${site.contacts.email}`" style="color: #b9c5e0">{{ site.contacts.email }}</a>
        <a :href="site.contacts.telegram" target="_blank" rel="noopener" style="color: #b9c5e0">
          {{ site.contacts.telegramLabel }}
        </a>
      </span>
    </div>
  </footer>
</template>
