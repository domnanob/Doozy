# 🧰 Doozy tech stack

Doozy is built as **one TypeScript codebase for Web, iOS and Android**: an Expo app, a small API, and PostgreSQL. This fits a solo developer and matches the [database schema](database/README.md), which was designed for PostgreSQL with its own login tables.

## The stack

| Layer | Choice | Why it fits Doozy |
|---|---|---|
| App (Web, iOS, Android) | [Expo](https://expo.dev) (React Native) with [Expo Router](https://docs.expo.dev/router/introduction/), TypeScript | One codebase for all three platforms; file-based routes map to the 12 MVP screens |
| Styling | [NativeWind](https://www.nativewind.dev) (Tailwind classes) | The Doozy palette becomes named tokens used everywhere (see below) |
| Animation | [Reanimated](https://docs.swmansion.com/react-native-reanimated/), plus a confetti library | Bouncy checkboxes, progress rings, the goal-complete celebration |
| Data fetching | [TanStack Query](https://tanstack.com/query) | Caching, and instant ticks (optimistic updates) when a task is completed |
| Translations | [i18next](https://www.i18next.com) with `en.json` and `hu.json`, `Intl` for dates and numbers | Keeps translations out of app code; localised dates and "2 days left" / "2 nap van hátra" |
| API | [Hono](https://hono.dev) on Node, with [Zod](https://zod.dev) validation | Small and fast; request and response types shared with the app |
| Database | PostgreSQL with [Drizzle ORM](https://orm.drizzle.team) and its migrations | The DBML schema becomes Drizzle tables almost line for line |
| Auth | Own email + password login in the API (hashed passwords, refresh tokens) | Uses the `users`, `auth_sessions` and `password_reset_tokens` tables as designed |
| Tests | [Vitest](https://vitest.dev) for API and shared logic, React Native Testing Library for screens | Covers the easy-to-break rules: streaks, overdue, progress %, time zones |
| CI | GitHub Actions: type check, lint and tests on every pull request | Nothing reaches `main` without a green build |
| Hosting | Neon or Supabase for Postgres, Fly.io or Railway for the API, [EAS](https://docs.expo.dev/eas/) for app builds and store submission | Free or cheap tiers until the beta |
| Local development | Docker Compose for Postgres, pnpm workspaces | One command to start the database; one install for the whole repo |

## Repo layout

```
doozy/
├── apps/
│   ├── mobile/        # Expo app: Web, iOS and Android
│   └── api/           # Hono API
├── packages/
│   └── shared/        # Types, Zod schemas, domain rules (progress, streaks)
├── docs/              # README assets, designs, database schema, this file
├── docker-compose.yml # Local PostgreSQL
└── pnpm-workspace.yaml
```

## Design tokens

The colours from the README become NativeWind theme tokens, so no screen hard-codes a hex value.

| Token | Value | Use |
|---|---|---|
| `bg` | `#14121C` | Background (deep charcoal) |
| `primary` | `#8B5CF6` | Primary accent (violet) |
| `success` | `#22C55E` | Completed tasks, positive progress |
| `reward` | `#FBBF24` | Rewards, achievements, streaks |

Spacing, type styles and the remaining colours come from the [Figma design file](https://www.figma.com/design/JUSDBU0ajAdpOzcPEJo4Wy).

## Alternative considered: Supabase

Using Supabase for login and data directly from the app would be faster to start, with no API to host. Its built-in login would replace `users.password_hash`, `auth_sessions` and `password_reset_tokens`, so the schema would change, and business rules (streaks, reward unlocking) would move into database functions or edge functions. We chose our own API to keep the schema as designed and the rules in plain TypeScript. Supabase can still host the PostgreSQL database.
