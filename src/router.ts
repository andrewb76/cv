import { createRouter, createWebHistory } from 'vue-router'
import CvView from '@/views/CvView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'cv',
      component: CvView,
      meta: { title: 'Андрей Бутов — Backend Team Lead / Senior Backend Engineer' },
    },
    {
      path: '/projects',
      name: 'projects',
      component: () => import('@/views/ProjectsView.vue'),
      meta: { title: 'Атлас проектов — Андрей Бутов' },
    },
    { path: '/:pathMatch(.*)*', redirect: '/' },
  ],
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.hash) return { el: to.hash, behavior: 'smooth', top: 76 }
    return { top: 0 }
  },
})

router.afterEach((to) => {
  if (to.meta?.title) document.title = String(to.meta.title)
})

export default router
