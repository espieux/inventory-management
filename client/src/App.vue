<template>
  <div class="app-shell" :class="{ 'nav-open': navOpen, 'sidebar-collapsed': sidebarCollapsed }">
    <aside id="app-sidebar" class="sidebar">
      <div class="sidebar-brand">
        <span class="brand-mark" aria-hidden="true">{{ t('nav.companyName').charAt(0) }}</span>
        <h1>{{ t('nav.companyName') }}</h1>
        <span class="subtitle">{{ t('nav.subtitle') }}</span>
      </div>
      <nav class="sidebar-nav" :aria-label="t('nav.mainNavigation')">
        <router-link to="/" class="nav-item" exact-active-class="is-active" :title="t('nav.overview')">
          <svg class="nav-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="9"/><rect x="14" y="3" width="7" height="5"/><rect x="14" y="12" width="7" height="9"/><rect x="3" y="16" width="7" height="5"/></svg>
          <span>{{ t('nav.overview') }}</span>
        </router-link>
        <router-link to="/inventory" class="nav-item" active-class="is-active" :title="t('nav.inventory')">
          <svg class="nav-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M21 8l-9-5-9 5v8l9 5 9-5V8z"/><path d="M3 8l9 5 9-5M12 13v8"/></svg>
          <span>{{ t('nav.inventory') }}</span>
        </router-link>
        <router-link to="/orders" class="nav-item" active-class="is-active" :title="t('nav.orders')">
          <svg class="nav-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M9 4h6a1 1 0 011 1v1H8V5a1 1 0 011-1z"/><path d="M8 6H6a1 1 0 00-1 1v13a1 1 0 001 1h12a1 1 0 001-1V7a1 1 0 00-1-1h-2"/><path d="M9 12h6M9 16h4"/></svg>
          <span>{{ t('nav.orders') }}</span>
        </router-link>
        <router-link to="/spending" class="nav-item" active-class="is-active" :title="t('nav.finance')">
          <svg class="nav-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="6" width="20" height="13" rx="2"/><path d="M2 10h20M6 15h4"/></svg>
          <span>{{ t('nav.finance') }}</span>
        </router-link>
        <router-link to="/demand" class="nav-item" active-class="is-active" :title="t('nav.demandForecast')">
          <svg class="nav-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/></svg>
          <span>{{ t('nav.demandForecast') }}</span>
        </router-link>
        <router-link to="/reports" class="nav-item" active-class="is-active" :title="t('nav.reports')">
          <svg class="nav-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13h6M9 17h6"/></svg>
          <span>{{ t('nav.reports') }}</span>
        </router-link>
      </nav>
      <div class="sidebar-footer">
        <LanguageSwitcher />
        <ProfileMenu
          @show-profile-details="showProfileDetails = true"
          @show-tasks="showTasks = true"
        />
        <button
          class="theme-btn"
          type="button"
          :aria-label="theme === 'dark' ? t('nav.lightMode') : t('nav.darkMode')"
          :title="t('nav.toggleTheme')"
          @click="toggleTheme"
        >
          <svg v-if="theme === 'dark'" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
          <svg v-else aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/></svg>
          <span>{{ theme === 'dark' ? t('nav.lightMode') : t('nav.darkMode') }}</span>
        </button>
        <button
          class="theme-btn collapse-btn"
          type="button"
          aria-controls="app-sidebar"
          :aria-expanded="!sidebarCollapsed"
          :aria-label="sidebarCollapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar')"
          :title="sidebarCollapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar')"
          @click="toggleSidebar"
        >
          <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path :d="sidebarCollapsed ? 'M9 6l6 6-6 6' : 'M15 6l-6 6 6 6'"/></svg>
        </button>
      </div>
    </aside>
    <div class="sidebar-overlay" @click="navOpen = false"></div>
    <div class="app-main">
      <header class="topbar">
        <button
          class="menu-btn"
          type="button"
          aria-controls="app-sidebar"
          :aria-expanded="navOpen"
          :aria-label="t('nav.openMenu')"
          @click="navOpen = !navOpen"
        >
          <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
        </button>
        <FilterBar />
      </header>
      <main class="content">
        <router-view />
      </main>
    </div>

    <ProfileDetailsModal
      :is-open="showProfileDetails"
      @close="showProfileDetails = false"
    />

    <TasksModal
      :is-open="showTasks"
      :tasks="tasks"
      @close="showTasks = false"
      @add-task="addTask"
      @delete-task="deleteTask"
      @toggle-task="toggleTask"
    />
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, computed, watch } from 'vue'
import { useRoute } from 'vue-router'
import { api } from './api'
import { useAuth } from './composables/useAuth'
import { useI18n } from './composables/useI18n'
import FilterBar from './components/FilterBar.vue'
import ProfileMenu from './components/ProfileMenu.vue'
import ProfileDetailsModal from './components/ProfileDetailsModal.vue'
import TasksModal from './components/TasksModal.vue'
import LanguageSwitcher from './components/LanguageSwitcher.vue'

export default {
  name: 'App',
  components: {
    FilterBar,
    ProfileMenu,
    ProfileDetailsModal,
    TasksModal,
    LanguageSwitcher
  },
  setup() {
    const { currentUser } = useAuth()
    const { t } = useI18n()
    const showProfileDetails = ref(false)
    const showTasks = ref(false)
    const apiTasks = ref([])

    // Merge mock tasks from currentUser with API tasks
    const tasks = computed(() => {
      return [...currentUser.value.tasks, ...apiTasks.value]
    })

    const loadTasks = async () => {
      try {
        apiTasks.value = await api.getTasks()
      } catch (err) {
        console.error('Failed to load tasks:', err)
      }
    }

    const addTask = async (taskData) => {
      try {
        const newTask = await api.createTask(taskData)
        // Add new task to the beginning of the array
        apiTasks.value.unshift(newTask)
      } catch (err) {
        console.error('Failed to add task:', err)
      }
    }

    const deleteTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const isMockTask = currentUser.value.tasks.some(t => t.id === taskId)

        if (isMockTask) {
          // Remove from mock tasks
          const index = currentUser.value.tasks.findIndex(t => t.id === taskId)
          if (index !== -1) {
            currentUser.value.tasks.splice(index, 1)
          }
        } else {
          // Remove from API tasks
          await api.deleteTask(taskId)
          apiTasks.value = apiTasks.value.filter(t => t.id !== taskId)
        }
      } catch (err) {
        console.error('Failed to delete task:', err)
      }
    }

    const toggleTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const mockTask = currentUser.value.tasks.find(t => t.id === taskId)

        if (mockTask) {
          // Toggle mock task status
          mockTask.status = mockTask.status === 'pending' ? 'completed' : 'pending'
        } else {
          // Toggle API task
          const updatedTask = await api.toggleTask(taskId)
          const index = apiTasks.value.findIndex(t => t.id === taskId)
          if (index !== -1) {
            apiTasks.value[index] = updatedTask
          }
        }
      } catch (err) {
        console.error('Failed to toggle task:', err)
      }
    }

    onMounted(loadTasks)

    // Theme: the inline script in index.html sets data-theme before mount
    const theme = ref(document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light')
    const hasSavedTheme = () => {
      try { return !!localStorage.getItem('app-theme') } catch { return false }
    }
    const toggleTheme = () => {
      theme.value = theme.value === 'dark' ? 'light' : 'dark'
      document.documentElement.dataset.theme = theme.value
      try { localStorage.setItem('app-theme', theme.value) } catch { /* storage unavailable */ }
    }
    const media = window.matchMedia('(prefers-color-scheme: dark)')
    const onSystemTheme = (e) => {
      if (hasSavedTheme()) return
      theme.value = e.matches ? 'dark' : 'light'
      document.documentElement.dataset.theme = theme.value
    }
    media.addEventListener('change', onSystemTheme)
    onUnmounted(() => media.removeEventListener('change', onSystemTheme))

    // Mobile drawer
    const route = useRoute()
    const navOpen = ref(false)
    watch(() => route.fullPath, () => { navOpen.value = false })
    const onKeydown = (e) => { if (e.key === 'Escape') navOpen.value = false }
    onMounted(() => window.addEventListener('keydown', onKeydown))
    onUnmounted(() => window.removeEventListener('keydown', onKeydown))

    // Sidebar rail: a saved choice wins; otherwise follow the breakpoint until the user toggles
    const readSidebarPref = () => {
      try { return localStorage.getItem('sidebar-collapsed') } catch { return null }
    }
    const savedPref = readSidebarPref()
    let userChoseSidebar = savedPref === '1' || savedPref === '0'
    const railMedia = window.matchMedia('(max-width: 1279px)')
    const sidebarCollapsed = ref(userChoseSidebar ? savedPref === '1' : railMedia.matches)
    const onRailMedia = (e) => { if (!userChoseSidebar) sidebarCollapsed.value = e.matches }
    const toggleSidebar = () => {
      userChoseSidebar = true
      sidebarCollapsed.value = !sidebarCollapsed.value
      try { localStorage.setItem('sidebar-collapsed', sidebarCollapsed.value ? '1' : '0') } catch { /* storage unavailable */ }
    }
    railMedia.addEventListener('change', onRailMedia)
    onUnmounted(() => railMedia.removeEventListener('change', onRailMedia))

    return {
      t,
      theme,
      sidebarCollapsed,
      toggleSidebar,
      toggleTheme,
      navOpen,
      showProfileDetails,
      showTasks,
      tasks,
      addTask,
      deleteTask,
      toggleTask
    }
  }
}
</script>

<style>
:root {
  color-scheme: light;
  --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px;
  --space-5: 20px; --space-6: 24px; --space-7: 32px; --space-8: 48px;
  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --text-xs: 12px; --text-sm: 13px; --text-base: 14px; --text-lg: 16px;
  --text-xl: 20px; --text-2xl: 24px;
  --leading: 1.5;
  --radius-sm: 6px; --radius: 8px; --radius-lg: 12px;
  --sidebar-width: 240px;
  --sidebar-collapsed-width: 64px;
  --topbar-height: 56px;

  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-surface-2: #f1f5f9;
  --color-border: #e2e8f0;
  --color-border-strong: #cbd5e1;
  --color-text: #0f172a;
  --color-text-secondary: #334155;
  --color-muted: #64748b;
  --color-primary: #2563eb;
  --color-primary-hover: #1d4ed8;
  --color-primary-soft: #eff6ff;
  --color-on-primary: #ffffff;
  --color-success: #15803d; --color-success-soft: #dcfce7;
  --color-warning: #b45309; --color-warning-soft: #fef3c7;
  --color-danger: #b91c1c; --color-danger-soft: #fee2e2;
  --color-overlay: rgb(15 23 42 / 0.5);
  --shadow-sm: 0 1px 2px rgb(15 23 42 / 0.06);
  --shadow: 0 1px 3px rgb(15 23 42 / 0.08), 0 1px 2px rgb(15 23 42 / 0.04);
  --shadow-lg: 0 10px 30px rgb(15 23 42 / 0.12);
  --focus-ring: 0 0 0 3px rgb(37 99 235 / 0.35);
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --color-bg: #020617;
  --color-surface: #0f172a;
  --color-surface-2: #1e293b;
  --color-border: #1e293b;
  --color-border-strong: #334155;
  --color-text: #f1f5f9;
  --color-text-secondary: #cbd5e1;
  --color-muted: #94a3b8;
  --color-primary: #3b82f6;
  --color-primary-hover: #60a5fa;
  --color-primary-soft: rgb(59 130 246 / 0.15);
  --color-on-primary: #ffffff;
  --color-success: #4ade80; --color-success-soft: rgb(34 197 94 / 0.15);
  --color-warning: #fbbf24; --color-warning-soft: rgb(245 158 11 / 0.15);
  --color-danger: #f87171; --color-danger-soft: rgb(239 68 68 / 0.15);
  --color-overlay: rgb(2 6 23 / 0.7);
  --shadow-sm: 0 1px 2px rgb(0 0 0 / 0.4);
  --shadow: 0 1px 3px rgb(0 0 0 / 0.5);
  --shadow-lg: 0 10px 30px rgb(0 0 0 / 0.6);
  --focus-ring: 0 0 0 3px rgb(59 130 246 / 0.5);
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: var(--font-sans);
  font-size: var(--text-base);
  line-height: var(--leading);
  background: var(--color-bg);
  color: var(--color-text);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
textarea:focus-visible {
  outline: none;
  box-shadow: var(--focus-ring);
}

/* App shell */
.app-shell {
  display: grid;
  grid-template-columns: var(--sidebar-width) minmax(0, 1fr);
  min-height: 100vh;
  transition: grid-template-columns 0.2s ease;
}

.brand-mark,
.collapse-btn {
  display: none;
}

.sidebar {
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
  padding: var(--space-4);
  background: var(--color-surface);
  border-right: 1px solid var(--color-border);
  z-index: 200;
}

.sidebar-brand {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
  padding: var(--space-2) var(--space-3) var(--space-4);
  border-bottom: 1px solid var(--color-border);
}

.sidebar-brand h1 {
  font-size: var(--text-lg);
  font-weight: 700;
  color: var(--color-text);
  letter-spacing: -0.01em;
}

.subtitle {
  font-size: var(--text-xs);
  color: var(--color-muted);
}

.sidebar-nav {
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius);
  color: var(--color-muted);
  text-decoration: none;
  font-size: var(--text-base);
  font-weight: 500;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.nav-item:hover {
  background: var(--color-bg);
  color: var(--color-text);
}

.nav-item.is-active {
  background: var(--color-primary-soft);
  color: var(--color-primary);
}

.nav-icon {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
}

.sidebar-footer {
  margin-top: auto;
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  padding-top: var(--space-4);
  border-top: 1px solid var(--color-border);
}

.theme-btn,
.menu-btn {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  height: 36px;
  padding: 0 var(--space-3);
  background: var(--color-surface);
  color: var(--color-text-secondary);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius);
  font: inherit;
  font-size: var(--text-sm);
  cursor: pointer;
}

.theme-btn:hover,
.menu-btn:hover {
  background: var(--color-surface-2);
}

.theme-btn svg,
.menu-btn svg {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
}

.menu-btn {
  display: none;
  padding: 0;
  width: 36px;
  justify-content: center;
}

.sidebar-overlay {
  display: none;
}

.app-main {
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.topbar {
  position: sticky;
  top: 0;
  z-index: 100;
  display: flex;
  align-items: center;
  gap: var(--space-3);
  min-height: var(--topbar-height);
  padding: var(--space-2) var(--space-7);
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
}

.topbar > :not(.menu-btn) {
  flex: 1;
  min-width: 0;
}

.content {
  flex: 1;
  width: 100%;
  max-width: 1440px;
  margin: 0 auto;
  padding: var(--space-7);
}

@media (max-width: 767px) {
  .app-shell {
    grid-template-columns: minmax(0, 1fr);
  }

  /* the drawer always shows labels, so collapsing has no effect here */
  .sidebar .theme-btn.collapse-btn {
    display: none;
  }

  /* the wrapped filter bar is too tall to stay pinned on small screens */
  .topbar {
    position: static;
    padding: var(--space-2) var(--space-4);
  }

  .sidebar {
    position: fixed;
    top: 0;
    left: 0;
    bottom: 0;
    width: var(--sidebar-width);
    max-width: 85vw;
    transform: translateX(-100%);
    transition: transform 0.2s ease;
    box-shadow: var(--shadow-lg);
  }

  .nav-open .sidebar {
    transform: translateX(0);
  }

  .sidebar-overlay {
    display: block;
    position: fixed;
    inset: 0;
    z-index: 150;
    background: var(--color-overlay);
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s ease;
  }

  .nav-open .sidebar-overlay {
    opacity: 1;
    pointer-events: auto;
  }

  .menu-btn {
    display: inline-flex;
    margin-left: var(--space-4);
  }

  .topbar {
    flex-wrap: wrap;
  }

  .content {
    padding: var(--space-4);
  }
}

/* Icons-only rail; below 768px the drawer always shows labels */
@media (min-width: 768px) {
  .app-shell.sidebar-collapsed {
    grid-template-columns: var(--sidebar-collapsed-width) minmax(0, 1fr);
  }

  .collapse-btn {
    display: inline-flex;
    justify-content: center;
  }

  .sidebar-collapsed .sidebar {
    padding: var(--space-4) var(--space-2);
    /* footer dropdowns open to the right, past the 64px rail */
    overflow: visible;
  }

  .sidebar-collapsed .sidebar-brand {
    align-items: center;
    padding: 0 0 var(--space-4);
  }

  .sidebar-collapsed .brand-mark {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 36px;
    height: 36px;
    border-radius: var(--radius);
    background: var(--color-primary);
    color: var(--color-on-primary);
    font-weight: 700;
    font-size: var(--text-lg);
  }

  .sidebar-collapsed .subtitle {
    display: none;
  }

  /* visually hidden but still read by screen readers */
  .sidebar-collapsed .sidebar-brand h1,
  .sidebar-collapsed .nav-item span,
  .sidebar-collapsed .theme-btn span,
  .sidebar-collapsed .language-label,
  .sidebar-collapsed .profile-name {
    position: absolute;
    width: 1px;
    height: 1px;
    margin: -1px;
    overflow: hidden;
    clip: rect(0 0 0 0);
    white-space: nowrap;
  }

  .sidebar-collapsed .nav-item,
  .sidebar-collapsed .theme-btn,
  .sidebar-collapsed .language-button,
  .sidebar-collapsed .profile-button {
    justify-content: center;
    padding-left: 0;
    padding-right: 0;
  }

  .sidebar-collapsed .sidebar-footer .chevron {
    display: none;
  }

  .sidebar-collapsed .sidebar-footer .dropdown-menu {
    right: auto;
    left: 0;
    min-width: 220px;
  }
}

@media (prefers-reduced-motion: reduce) {
  .app-shell,
  .sidebar,
  .sidebar-overlay,
  .nav-item {
    transition: none;
  }
}

/* Shared building blocks */
.page-header {
  margin-bottom: var(--space-6);
}

.page-header h2 {
  font-size: var(--text-2xl);
  font-weight: 600;
  color: var(--color-text);
  margin-bottom: var(--space-1);
  letter-spacing: -0.02em;
}

.page-header p {
  color: var(--color-muted);
  font-size: var(--text-base);
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: var(--space-4);
  margin-bottom: var(--space-6);
}

.stat-card {
  background: var(--color-surface);
  padding: var(--space-5);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-sm);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.stat-card:hover {
  border-color: var(--color-border-strong);
  box-shadow: var(--shadow);
}

.stat-label {
  color: var(--color-muted);
  font-size: var(--text-sm);
  font-weight: 500;
  margin-bottom: var(--space-2);
}

.stat-value {
  font-size: var(--text-2xl);
  font-weight: 600;
  color: var(--color-text);
  font-variant-numeric: tabular-nums;
  letter-spacing: -0.02em;
}

.stat-card.warning .stat-value { color: var(--color-warning); }
.stat-card.success .stat-value { color: var(--color-success); }
.stat-card.danger .stat-value { color: var(--color-danger); }
.stat-card.info .stat-value { color: var(--color-primary); }

.card {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-sm);
  margin-bottom: var(--space-5);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-3);
  border-bottom: 1px solid var(--color-border);
}

.card-title {
  font-size: var(--text-lg);
  font-weight: 600;
  color: var(--color-text);
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead {
  background: var(--color-surface-2);
}

th {
  text-align: left;
  padding: var(--space-3) var(--space-4);
  font-weight: 600;
  color: var(--color-muted);
  font-size: var(--text-xs);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

td {
  padding: var(--space-3) var(--space-4);
  border-top: 1px solid var(--color-border);
  color: var(--color-text-secondary);
  font-size: var(--text-base);
}

tbody tr {
  transition: background-color 0.15s ease;
}

tbody tr:hover {
  background: var(--color-surface-2);
}

.badge {
  display: inline-block;
  padding: var(--space-1) var(--space-3);
  border-radius: 999px;
  font-size: var(--text-xs);
  font-weight: 600;
  white-space: nowrap;
  background: var(--color-surface-2);
  color: var(--color-text-secondary);
}

.badge.success,
.badge.increasing {
  background: var(--color-success-soft);
  color: var(--color-success);
}

.badge.warning,
.badge.medium {
  background: var(--color-warning-soft);
  color: var(--color-warning);
}

.badge.danger,
.badge.decreasing,
.badge.high {
  background: var(--color-danger-soft);
  color: var(--color-danger);
}

.badge.info,
.badge.low {
  background: var(--color-primary-soft);
  color: var(--color-primary);
}

.badge.stable {
  background: var(--color-surface-2);
  color: var(--color-text-secondary);
}

.loading {
  text-align: center;
  padding: var(--space-8);
  color: var(--color-muted);
  font-size: var(--text-base);
}

.error {
  background: var(--color-danger-soft);
  border: 1px solid var(--color-danger);
  color: var(--color-danger);
  padding: var(--space-4);
  border-radius: var(--radius);
  margin: var(--space-4) 0;
  font-size: var(--text-base);
}
</style>
