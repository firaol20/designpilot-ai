# Stack: Next.js

Next.js (App Router and Pages Router) conventions for design work. Load this when implementing UI in a Next.js project. Also load `react.md` — React rules apply.

## 1. App Router Structure

- `app/` directory: each route is a folder with `page.tsx`, optional `layout.tsx`, `loading.tsx`, `error.tsx`, `not-found.tsx`.
- **Use the file conventions**: `loading.tsx` gives free loading states; `error.tsx` gives error boundaries — implement them rather than handling everything in components.
- Layouts persist across navigation — put shared UI (nav, sidebar, providers) in layouts, not pages.
- Route groups `(group)` and parallel routes `@slot` for complex layouts without URL changes.

## 2. Server vs Client Components

- Default to Server Components; add `'use client'` only where interactivity requires it (state, effects, browser APIs, event handlers).
- Push `'use client'` boundaries as deep as possible — a client component at the leaf doesn't force the whole tree client-side.
- Pass server-fetched data down as props; don't fetch in client components what the server can provide.

## 3. Data and Loading States

- `loading.tsx` per route segment gives instant loading UI during navigation — design it (skeleton matching the page layout beats a spinner).
- `Suspense` boundaries for granular streaming; pair with skeleton fallbacks.
- Error states: `error.tsx` boundaries per segment; form errors stay local.
- Empty states are a design responsibility — implement them.

## 4. Styling in Next.js

- CSS Modules, global CSS, Tailwind, or CSS-in-JS — follow the project's existing setup.
- Fonts: use `next/font` for optimized font loading (no layout shift, self-hosted).
- Images: always `next/image` — get optimization, lazy loading, and CLS prevention free.
- Metadata API for per-route titles/descriptions — part of UX.

## 5. Navigation and UX

- `<Link>` for all internal navigation — never `<a>` (loses prefetching and client-side routing).
- Prefetching is automatic for viewport-visible links; design nav so primary destinations prefetch.
- `usePathname`/`useSearchParams` for active states — requires client component or server-side pathname.
- Back/forward must preserve scroll and state appropriately.

## 6. Performance

- Server Components reduce JS shipped — keep client bundles small.
- `next/dynamic` for heavy client components below the fold.
- Cache/revalidate strategies affect perceived speed; stale-while-revalidate patterns keep UI responsive.
- Measure with real builds (`next build` + Lighthouse), not dev mode.

## 7. Anti-Patterns

- `'use client'` at the page root making everything client-side.
- `<a href>` for internal links.
- Raw `<img>` instead of `next/image`.
- Missing `loading.tsx`/`error.tsx` leaving users staring at nothing.
- Fetching data in client components when a server component could.
