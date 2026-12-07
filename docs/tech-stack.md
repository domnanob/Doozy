# 🧰 Doozy tech stack

Doozy is built as **an Expo app for Web, iOS and Android, talking to a Laravel API** in front of PostgreSQL. Both live in this one repository. Laravel was chosen for the backend because it brings login, validation, migrations, queues, scheduling and email out of the box, and because Doozy is a chance to get stronger in Laravel.

## The stack

| Layer | Choice | Why it fits Doozy |
|---|---|---|
| App (Web, iOS, Android) | [Expo](https://expo.dev) (React Native) with [Expo Router](https://docs.expo.dev/router/introduction/), TypeScript | One codebase for all three platforms; file-based routes map to the 12 MVP screens |
| Styling | [NativeWind](https://www.nativewind.dev) (Tailwind classes) | The Doozy palette becomes named tokens used everywhere (see below) |
| Animation | [Reanimated](https://docs.swmansion.com/react-native-reanimated/), plus a confetti library | Bouncy checkboxes, progress rings, the goal-complete celebration |
| Data fetching | [TanStack Query](https://tanstack.com/query) | Caching, and instant ticks (optimistic updates) when a task is completed |
| Translations | [i18next](https://www.i18next.com) with `en.json` and `hu.json`, `Intl` for dates and numbers | Keeps translations out of app code; localised dates and "2 days left" / "2 nap van hátra" |
| API | [Laravel 13](https://laravel.com/docs/releases) on PHP 8.3+ | Routing, Form Request validation, Eloquent, API Resources for JSON |
| Auth | [Laravel Sanctum](https://laravel.com/docs/sanctum) API tokens, Laravel's password reset | One token per signed-in device; "Remember me" = a longer token lifetime |
| Background work | Laravel queues and the task scheduler | Daily nudge, deadline alerts, streak roll-ups, reward unlocking |
| Email | Laravel Mail (Mailpit locally, a transactional provider such as Postmark or Resend in production) | Email verification and "Forgot password?" |
| Database | PostgreSQL, schema as [Laravel migrations](https://laravel.com/docs/migrations) | Migrations are written from [`doozy.dbml`](database/doozy.dbml) table by table |
| API types for the app | [Scramble](https://scramble.dedoc.co) (OpenAPI docs from Laravel code) + [openapi-typescript](https://openapi-ts.dev) | The app gets TypeScript types generated from the API instead of hand-copied ones |
| Tests | [Pest](https://pestphp.com) for the API, Jest with React Native Testing Library for the app | Covers the easy-to-break rules: streaks, overdue, progress %, time zones |
| CI | GitHub Actions: Pint + Pest for the API, type check + lint + tests for the app, on every pull request | Nothing reaches `main` without a green build |
| Hosting | [Laravel Cloud](https://cloud.laravel.com) (or Forge with a small VPS) for the API and PostgreSQL, [EAS](https://docs.expo.dev/eas/) for app builds and store submission | Push-to-deploy for the API; cheap until the beta |
| Local development | [Laravel Sail](https://laravel.com/docs/sail) (Docker: PHP, PostgreSQL, Mailpit) or [Herd](https://herd.laravel.com), pnpm for the app | One command to start the backend and its database |

## Repo layout

```
doozy/
├── apps/
│   ├── mobile/        # Expo app: Web, iOS and Android (TypeScript, pnpm)
│   └── api/           # Laravel API (PHP, Composer)
├── packages/
│   └── api-types/     # TypeScript types generated from the API's OpenAPI spec
├── docs/              # README assets, designs, database schema, this file
└── pnpm-workspace.yaml
```

The two apps are separate at runtime: the app calls the API over HTTPS and never touches the database. Inside `apps/api`, the usual Laravel structure applies: domain rules (progress, streaks, reward unlocking) live in small service classes under `app/Services`, so they can be tested on their own.

## Auth and the schema

The auth tables in [`doozy.dbml`](database/doozy.dbml) follow Laravel's own shapes, so the framework code works unchanged:

- `users.password` holds the bcrypt hash; models use UUID keys (`HasUuids`).
- `personal_access_tokens` is Sanctum's table: one row per signed-in device, deleted on sign out.
- `password_reset_tokens` is Laravel's default table for "Forgot password?".

The app stores its token in secure storage (`expo-secure-store`) on iOS and Android. For the web build, the same token approach is used to keep one code path.

## Design tokens

The colours from the README become NativeWind theme tokens, so no screen hard-codes a hex value.

| Token | Value | Use |
|---|---|---|
| `bg` | `#14121C` | Background (deep charcoal) |
| `primary` | `#8B5CF6` | Primary accent (violet) |
| `success` | `#22C55E` | Completed tasks, positive progress |
| `reward` | `#FBBF24` | Rewards, achievements, streaks |

Spacing, type styles and the remaining colours come from the [Figma design file](https://www.figma.com/design/JUSDBU0ajAdpOzcPEJo4Wy).

## Alternatives considered

- **TypeScript API (Hono + Drizzle):** one language and shared types with the app, but login, queues, scheduling and email would be assembled by hand. Laravel covers those out of the box.
- **Supabase:** fastest start with no API to host, but its built-in login replaces the auth tables and business rules would move into database or edge functions.
