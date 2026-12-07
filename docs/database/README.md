# 🗄️ Doozy database (MVP)

The data model behind the [MVP screens](../design/README.md), written in [DBML](https://dbml.dbdiagram.io/) so it can be opened as an ER diagram on [dbdiagram.io](https://dbdiagram.io).

| File | What's inside |
|---|---|
| [`doozy.dbml`](doozy.dbml) | The schema: source of truth for the ER diagram |
| [`doozy.sql`](doozy.sql) | PostgreSQL DDL generated from the DBML (`dbml2sql doozy.dbml --postgres`) |

## Open the ER diagram

1. Go to [dbdiagram.io/d](https://dbdiagram.io/d).
2. Replace the sample code on the left with the contents of [`doozy.dbml`](doozy.dbml).
3. The diagram appears on the right, with tables coloured in three groups.

## Tables at a glance

| Group | Table | Backs which screen |
|---|---|---|
| 🟣 Accounts | `users` | Registration, Login, Profile (name, language, theme) |
| | `notification_settings` | Onboarding preferences, Settings → Notifications |
| | `personal_access_tokens` | Login with "Remember me" (Laravel Sanctum API tokens, one per device) |
| | `password_reset_tokens` | "Forgot password?" (Laravel default table) |
| 🟢 Goals & tasks | `categories` | Health and fitness, Education, Finance… (built-in, translatable, or custom) |
| | `goals` | Goals overview, Goal details, Create goal (simple or custom) |
| | `tasks` | Today's tasks, Goal details task list, Task details (deadline, priority, order) |
| | `task_events` | Task details → History ("Deadline moved from 7 Feb") |
| 🟡 Motivation | `rewards` | Create goal → Reward, Rewards (locked, ready to claim, claimed) |
| | `streaks` | 🔥 streak counter and best streak |
| | `daily_activity` | Activity heatmap, "Today's progress", tasks done / goals reached stats |
| | `achievements`, `user_achievements` | Achievements ("Week Warrior") and celebrations |
| | `notifications` | Daily nudge, deadline alerts, streak and reward celebrations |

## Design decisions

- **Laravel-shaped auth tables:** `users.password`, `personal_access_tokens` and `password_reset_tokens` follow Laravel and Sanctum's own migrations, so the framework's login, token and password-reset code works unchanged. Models use UUID keys (`HasUuids`).

- **Derived, not stored:** goal progress %, "days left" and the *Overdue* filter are calculated from `tasks` and `goals.deadline`.
- **One reward per goal**, optional (`rewards.goal_id` is unique). Its status moves `locked → unlocked → claimed`.
- **Archive and delete are separate:** `goals.archived_at` powers the Archived filter; `deleted_at` is a soft delete.
- **Bilingual by design:** built-in categories and achievements store a translation key (`slug`, `code`), never translated text. User-written goal and task names are stored as typed.
- **Time zones matter:** "today", streaks and reminders use `users.timezone`, and `daily_activity.date` is the user's local date.
- **`daily_activity` and `streaks` are roll-ups** kept up to date when tasks are completed or reopened, so the dashboard and heatmap stay fast. They can be rebuilt from `tasks` and `task_events`.
- **Weeks always start on Monday**, so there is no per-user week-start setting.
- **Social features are out of scope** for the MVP, so there are no friend or sharing tables yet.
