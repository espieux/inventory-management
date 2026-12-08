---
name: vue-saas-redesign
description: "Redesign a Vue 3 app's UI into a modern SaaS-style interface - left vertical sidebar navigation replacing a top nav bar, a consistent spacing and type scale via CSS custom properties, and polished cards, tables and controls. Use when asked to redesign, modernize, restyle or \"make it look like a SaaS app\", or to move navigation into a sidebar, in a Vue 3 project."
---

# Vue 3 SaaS Redesign

Turn an existing Vue 3 app into a clean SaaS layout: a fixed left sidebar, a slim top bar, and one shared set of design tokens. This is a **visual and layout change only**. The app must behave exactly as before.

Work through the six steps in order. Don't skip Discover.

## 1. Discover (read only, no edits yet)

Find these things and write them down as a short inventory before you change anything:

| What | How to find it |
|------|----------------|
| Router and routes | grep `createRouter`, `routes:` (often `src/main.js` or `src/router/index.js`) |
| Root layout | the component holding `<router-view>`, usually `src/App.vue` |
| Current navigation | `<header>`, `<nav>`, `router-link`, any `$route.path ===` checks |
| Global styles | the unscoped `<style>` in the root layout, `src/style.css`, `src/assets/*.css`, imports in `main.js` |
| Existing tokens | grep `:root`, `--` custom properties |
| Hardcoded values | grep `style="`, repeated hex colors, repeated `px` paddings |
| i18n | grep `t(`, `$t(`, `useI18n` |
| Header extras | language switcher, profile menu, notifications, global filters, search |
| Project rules | every `CLAUDE.md`: palette, "no emojis", which agent must edit `.vue` files |

Example from one app: the root `App.vue` had `header.top-nav` with six `router-link`s, a language switcher and a profile menu, then a global `FilterBar` under the header. It had no CSS variables, and one view had 19 inline `style=` attributes.

## 2. Design tokens

Add **one** `:root` block to the existing global stylesheet. Don't create a second theme file. If the project already has a palette (in `CLAUDE.md` or existing CSS), map these names to it. Otherwise use these defaults:

```css
:root {
  /* spacing: 4px base */
  --space-1: 4px;  --space-2: 8px;  --space-3: 12px; --space-4: 16px;
  --space-5: 20px; --space-6: 24px; --space-7: 32px; --space-8: 48px;

  /* type */
  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --text-xs: 12px; --text-sm: 13px; --text-base: 14px; --text-lg: 16px;
  --text-xl: 20px; --text-2xl: 24px;
  --leading: 1.5;

  /* color */
  --color-bg: #f8fafc;        /* page */
  --color-surface: #ffffff;   /* cards, sidebar */
  --color-border: #e2e8f0;
  --color-text: #0f172a;
  --color-muted: #64748b;
  --color-primary: #2563eb;
  --color-primary-soft: #eff6ff;
  --color-success: #16a34a; --color-warning: #d97706; --color-danger: #dc2626;

  /* shape */
  --radius-sm: 6px; --radius: 8px; --radius-lg: 12px;
  --shadow-sm: 0 1px 2px rgb(15 23 42 / 0.06);
  --shadow: 0 1px 3px rgb(15 23 42 / 0.08), 0 1px 2px rgb(15 23 42 / 0.04);
  --focus-ring: 0 0 0 3px rgb(37 99 235 / 0.35);

  /* layout */
  --sidebar-width: 240px;
  --topbar-height: 56px;
}
```

Rules: every padding, margin and gap uses a `--space-*` step. Font sizes come from the type scale. Avoid one-off values.

## 3. App shell

Change the root layout to this structure:

```
.app-shell (grid: var(--sidebar-width) 1fr)
├── aside.sidebar      brand, nav links, utilities pinned to the bottom
└── .app-main
    ├── header.topbar  menu button (mobile), page-level extras such as global filters
    └── main.content   <router-view />
```

Reference skeleton. Adapt the names, keep the app's own links and labels:

```vue
<div class="app-shell" :class="{ 'nav-open': navOpen }">
  <aside id="app-sidebar" class="sidebar">
    <div class="sidebar-brand"><!-- existing logo / app name --></div>
    <nav class="sidebar-nav" aria-label="Main">
      <router-link to="/" class="nav-item" exact-active-class="is-active">
        <svg class="nav-icon" aria-hidden="true" viewBox="0 0 24 24"><!-- path --></svg>
        <span>{{ t('nav.overview') }}</span>
      </router-link>
      <!-- one router-link per existing route, same order, same labels -->
    </nav>
    <div class="sidebar-footer"><!-- existing LanguageSwitcher, ProfileMenu --></div>
  </aside>
  <div class="sidebar-overlay" @click="navOpen = false" />
  <div class="app-main">
    <header class="topbar">
      <button class="menu-btn" type="button" aria-controls="app-sidebar"
              :aria-expanded="navOpen" aria-label="Open navigation"
              @click="navOpen = !navOpen">
        <svg aria-hidden="true" viewBox="0 0 24 24"><!-- hamburger path --></svg>
      </button>
      <!-- non-navigation header extras, e.g. a global FilterBar -->
    </header>
    <main class="content"><router-view /></main>
  </div>
</div>
```

Requirements:
- **Keep every route, label, i18n key, component and event listener** from the old header. Move them; don't delete them.
- Replace hand-written active checks (`:class="{ active: $route.path === '/x' }"`) with `active-class` / `exact-active-class`. Use exact matching for `/`. router-link already sets `aria-current="page"`.
- Sidebar: `position: sticky; top: 0; height: 100vh; overflow-y: auto`, surface color, right border. Nav items: `--space-2 --space-3` padding, `--radius`, muted text. Hover uses `--color-bg`. Active uses `--color-primary-soft` with `--color-primary` text.
- Responsive: below 1024px the grid becomes one column, the sidebar becomes a fixed off-canvas drawer (`transform: translateX(-100%)`, shown with `.nav-open`), and the overlay dims the page. Close the drawer on route change (`watch(() => route.fullPath, ...)`) and on Escape. Hide `.menu-btn` on desktop.
- Accessibility: visible `:focus-visible { box-shadow: var(--focus-ring) }` on links, buttons and inputs. Text contrast at least 4.5:1. Respect `prefers-reduced-motion` for the drawer transition.
- Icons: inline SVG (24px viewBox, `stroke="currentColor"`, 1.75 stroke width, 18px rendered). **Never emoji. Never add an icon package.**
- Keep `navOpen` and its watcher as the only new script state.

## 4. Consistency pass

Restyle the shared building blocks with tokens. Edit the existing global classes in place; don't rename them, because views depend on them:

- **Page header**: title `--text-2xl`/600, muted subtitle, `--space-6` bottom margin.
- **Cards**: surface color, 1px border, `--radius-lg`, `--shadow-sm`, `--space-6` padding. Card header separated by a border.
- **Stat / KPI cards**: grid with `repeat(auto-fit, minmax(220px, 1fr))` and a `--space-4` gap. Muted `--text-sm` label, `--text-2xl` value with tabular numbers.
- **Tables**: muted uppercase `--text-xs` header row on `--color-bg`, `--space-3 --space-4` cell padding, row borders only, hover row tint, numbers right-aligned.
- **Badges**: pill shape, `--text-xs`, soft background with matching status color.
- **Buttons and inputs**: same height (36px), `--radius`, focus ring. Primary uses `--color-primary`.
- **Modals**: `--radius-lg`, `--shadow`, `--space-6` padding, dim overlay.
- **Content width**: `.content` gets `--space-7` padding with `max-width: 1440px`.

Inline styles: replace inline spacing and colors with a class or token when the value is static. Leave dynamic bindings (`:style="{ width: pct + '%' }"`) alone. Keep chart series colors unless they clash with the new palette.

## 5. Hard rules (preserve behavior)

- No changes to script logic, API calls, data fetching, props, emits, routes or `:key`s.
- Keep every i18n call. New visible text (for example the menu button label) gets a translation key if the app uses i18n.
- No new npm dependencies.
- Only template structure for layout, classes and CSS change.
- Follow the project's delegation rules. If `CLAUDE.md` says `.vue` edits go through a specific agent (for example `vue-expert`), give each edit to that agent with the token block and these rules.
- Follow project design rules such as a fixed palette or "no emojis in UI". They override the defaults here.

## 6. Verify

1. Build: `npm run build` (or the project's build script) must pass.
2. Start the dev server. With Playwright, for **every route** at **1440x900** and **390x844**:
   - take a screenshot
   - check that the browser console has no errors
   - click each sidebar link: the URL changes and exactly one item is active
   - mobile only: the menu button opens the drawer, and the overlay click, Escape and route change each close it
   - open at least one modal and change one filter to confirm they still work
3. Check keyboard use: Tab reaches every nav item with a visible focus ring.
4. Report back with:
   - what changed (files, shell, tokens, classes)
   - what was left as-is and why (for example dynamic inline styles, chart colors)
   - before and after screenshots of the main page
