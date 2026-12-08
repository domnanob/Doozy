# 🗄️ Doozy database (MVP)

The data model behind the [MVP screens](../design/README.md), written in [DBML](https://dbml.dbdiagram.io/) so it can be opened as an ER diagram on [dbdiagram.io](https://dbdiagram.io).

| File | What's inside |
|---|---|
| [`doozy.dbml`](doozy.dbml) | The schema: source of truth for the ER diagram |
| [`doozy.sql`](doozy.sql) | PostgreSQL DDL generated from the DBML (`dbml2sql doozy.dbml --postgres`) |

## Open the ER diagram

1. Go to [dbdiagram.io/d](https://dbdiagram.io/d).
2. Replace the sample code on the left with the contents of [`doozy.dbml`](doozy.dbml).
3. The diagram appears on the right, with tables coloured in four groups.

## Tables at a glance

| Group | Table | Backs which screen |
|---|---|---|
| 🟣 Accounts | `users` | Registration, Login, Profile (name, language, theme) |
| | `notification_settings` | Onboarding preferences, Settings → Notifications |
| | `personal_access_tokens` | Login with "Remember me" (Laravel Sanctum API tokens, one per device) |
| | `password_reset_tokens` | "Forgot password?" (Laravel default table) |
| 🔵 Friends | `friendships` | Friends list, friend requests, finding friends by username |
| | `goal_members` | Who is in a goal, invites with accept / decline, who finished first |
| 🟢 Goals & tasks | `categories` | Health and fitness, Education, Finance… (built-in, translatable, or custom) |
| | `goals` | Goals overview, Goal details, Create goal (simple or custom; solo, shared, versus or dare) |
| | `tasks` | Today's tasks, Goal details task list, Task details (assignee, deadline, priority, order) |
| | `task_completions` | Ticking a task: one row per person, so everyone's progress is tracked separately |
| | `task_events` | Task details → History ("Deadline moved from 7 Feb") |
| 🟡 Motivation | `rewards` | Create goal → Reward, Rewards (locked, ready to claim, claimed) |
| | `streaks` | 🔥 streak counter and best streak |
| | `daily_activity` | Activity heatmap, "Today's progress", tasks done / goals reached stats |
| | `achievements`, `user_achievements` | Achievements ("Week Warrior") and celebrations |
| | `notifications` | Daily nudge, deadline alerts, celebrations, friend requests, invites, challenge results |

The pet on Home uses `users.pet_type` and `users.pet_name`; its mood is calculated (see below).

## Goal modes

Every goal has a `type` (simple = one task, custom = many tasks) and a `mode`:

| Mode | Who takes part | Tasks | Reward | Ends when |
|---|---|---|---|---|
| `solo` | Just me | Mine | Optional, mine | I tick everything |
| `shared` | Me and friends (`owner` + `member`s) | Assigned to one person, or to everyone (each ticks their own) | Optional, one for the whole group | Every task is done by everyone it is for |
| `versus` | Me and friends, competing | The same list for everyone | Optional prize for the winner | Someone finishes (`first_to_finish`) or the deadline passes (`most_by_deadline`) |
| `dare` | One friend; I'm the `challenger` and don't compete | The friend's | The reward I promise them | The friend ticks everything |

A dare is always a whole goal. A simple goal (one task) covers the single-task dare.

**Invites:** shared, versus and dare goals start as `pending`. Invited friends get a `goal_members` row with status `invited` and can accept or decline. The goal becomes `active` (and `started_at` is set) when every invitee has answered and at least one accepted. If everyone declines, it becomes `cancelled`. Once a versus or dare goal starts, its tasks are locked, so nobody can change the rules mid-game.

**Winning a versus challenge:** with `first_to_finish`, the first member to get `goal_members.finished_at` wins. With `most_by_deadline`, the most ticked tasks at the deadline wins, and a tie goes to whoever reached that count first. The winner is stored in `goals.winner_id` and becomes the reward's `recipient_id`.

## The pet's mood

The mood is calculated from `daily_activity` in the user's time zone, never stored:

| Mood | When |
|---|---|
| 😄 Happy | Everything due today is done |
| 🙂 Okay | Today isn't finished yet, or nothing is due |
| 😢 Sad | Yesterday had tasks due and none got done |
| 🤒 Sick | Two or more days in a row with due tasks and nothing done |

Days with nothing due don't count against you. One ticked task brings the pet back to okay.

## Design decisions

- **Laravel-shaped auth tables:** `users.password`, `personal_access_tokens` and `password_reset_tokens` follow Laravel and Sanctum's own migrations, so the framework's login, token and password-reset code works unchanged. Models use UUID keys (`HasUuids`).

- **Derived, not stored:** goal progress %, "days left", the *Overdue* filter and the pet's mood are calculated from `tasks`, `task_completions`, `goals.deadline` and `daily_activity`.
- **Ticks are per person:** whether a task is done lives in `task_completions`, not on the task, because in shared goals and challenges each person ticks their own. A solo goal is just a goal with one member, so the same code handles every mode.
- **Every goal has members:** the creator always gets a `goal_members` row (`owner`, or `challenger` in a dare). "My goals" means my accepted rows in `goal_members`.
- **Friends only:** you can only invite or challenge accepted friends. They find each other by `users.username`.
- **One reward per goal**, optional (`rewards.goal_id` is unique). `recipient_id` says who gets it: everyone, the dared friend or the winner. Its status moves `locked → unlocked → claimed`.
- **Archive and delete are separate:** `goals.archived_at` powers the Archived filter; `deleted_at` is a soft delete.
- **Bilingual by design:** built-in categories and achievements store a translation key (`slug`, `code`), never translated text. User-written goal and task names are stored as typed.
- **Time zones matter:** "today", streaks and reminders use `users.timezone`, and `daily_activity.date` is the user's local date.
- **`daily_activity` and `streaks` are roll-ups** kept up to date when tasks are completed or reopened, so the dashboard and heatmap stay fast. They can be rebuilt from `tasks` and `task_events`.
- **Weeks always start on Monday**, so there is no per-user week-start setting.
- **Streaks and `daily_activity` are personal:** a shared task counts for each person who has to do it.
- **`goals.visibility`:** `friends` lets friends watch a goal's progress; `private` shows it to its members only.
