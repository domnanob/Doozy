<p align="center">
  <img src="docs/images/banner.svg" alt="Doozy – Milestone tracking app" width="100%">
</p>

<p align="center">
  <b>Turn your goals into achievements.</b><br>
  A fun, gamified, dark-first goal tracker for Web, iOS and Android, in English and Hungarian.
</p>

<p align="center">
  <img alt="Status: planning" src="https://img.shields.io/badge/status-planning-8B5CF6">
  <img alt="Platforms" src="https://img.shields.io/badge/platforms-Web%20%7C%20iOS%20%7C%20Android-A855F7">
  <img alt="Languages" src="https://img.shields.io/badge/languages-EN%20%7C%20HU-22C55E">
  <img alt="Scope" src="https://img.shields.io/badge/release-MVP-FBBF24">
</p>

---

## 💡 The idea

Most to-do apps feel like a chore list. **Doozy** feels like a personal achievement system.

You set a **goal**, break it into **tasks**, and pick a **reward** you'll give yourself when you finish. Every tick of a checkbox fills a progress ring, keeps your streak alive and moves you one step closer to that reward. Small celebrations along the way make progress feel good, without turning your life into a complicated RPG.

In the middle of it all lives your **pet**, a little animal on the Home screen that's happy when you keep up and gets sad (or even sick) when you skip your tasks. And goals don't have to be lonely: do them **together with friends**, race them in a **versus challenge**, or **dare** a friend to finish a goal for a reward you promise.

> **Example:** *Goal:* Run a half marathon · *Tasks:* 10 km run, 15 km long run, buy running shoes… · *Reward:* 🎧 new headphones.

## 📱 A peek at the future app

> Early concept mockups. See [all MVP screens](docs/design/README.md) for the full set.

<p align="center">
  <img src="docs/design/mobile/05c-home-pet.svg" alt="Home with Mochi the pet" width="260">
  &nbsp;
  <img src="docs/design/mobile/15-shared-goal.svg" alt="Shared goal" width="260">
  &nbsp;
  <img src="docs/design/mobile/16-versus.svg" alt="Versus challenge" width="260">
</p>

<p align="center">
  <sub><b>Home</b>: your pet in the middle, happy when you keep up · <b>Shared goal</b>: tasks for one friend or everyone, one reward · <b>Versus</b>: same tasks, best one wins</sub>
</p>

<p align="center">
  <img src="docs/design/mobile/05e-home-pet-sad.svg" alt="Home when Mochi is sad" width="260">
  &nbsp;
  <img src="docs/images/goal-details.svg" alt="Goal details" width="260">
  &nbsp;
  <img src="docs/images/activity-calendar.svg" alt="Activity and streaks" width="260">
</p>

<p align="center">
  <sub><b>Missed a day?</b> Mochi gets sad, and one task cheers it up · <b>Goal details</b>: progress ring, tasks, locked reward · <b>Activity</b>: streaks, calendar, achievements</sub>
</p>

## ✨ Features (MVP)

| | Feature | What it does |
|---|---|---|
| 🎯 | **Simple & custom goals** | A single task with one deadline, or a bigger goal made of many tasks. |
| ✅ | **Tasks with deadlines & priority** | Add, edit, reorder and complete tasks; reopen them if needed. |
| 🏠 | **Home with your pet** | Your pet in the middle of the screen, today's tasks as simple check circles, upcoming deadlines and active goals. |
| 📊 | **Progress tracking** | Completion percentage, progress bars, tasks done and days remaining for every goal. |
| 🔥 | **Streaks & daily activity** | A calendar heatmap of your activity and a streak counter to keep momentum. |
| 🐾 | **Your pet** | A little animal on Home that is happy when you keep up with your tasks, and gets sad or sick when you don't. |
| 🤝 | **Friends & shared goals** | Add friends, work on a goal together, give tasks to one person or everyone, and share one reward. |
| ⚔️ | **Challenges** | Race a friend on the same tasks (first to finish or most done by the deadline wins), or dare a friend to finish a goal for a reward you promise. |
| 🎁 | **Personal rewards** | Attach a reward to a goal; it unlocks and can be claimed when the goal is done. |
| 🏆 | **Achievements & celebrations** | Playful animations and notifications when you finish tasks and goals. |
| 🗂️ | **Goal management** | Filter (All, Active, Completed, Overdue), sort, archive and delete goals. |
| 🌍 | **English & Hungarian** | Auto-detected language, manual switch, localised dates and numbers. |
| 🌙 | **Dark-first design** | Deep charcoal, violet accents, green for progress, gold for rewards. |

### Not in the MVP (on purpose)

Points, currencies, artificial levels, public profiles and pet customisation are left out for now. Shared goals and challenges are between friends only.

## 🖌️ Design files

| | File | What's inside |
|---|---|---|
| 🎨 | [**Doozy design file (Figma)**](https://www.figma.com/design/JUSDBU0ajAdpOzcPEJo4Wy) | Design system: colour and spacing tokens, type styles and the first components. |
| 📱 | [**Screen designs**](docs/design/README.md) | All MVP screens for mobile and desktop as SVG mockups, built on the same design system. |
| 🗄️ | [**Database ER diagram**](docs/database/README.md) | MVP data model in DBML, ready to open on dbdiagram.io. |
| 🧰 | [**Tech stack**](docs/tech-stack.md) | Expo app for Web, iOS and Android, Laravel API, PostgreSQL. |
| 🗺️ | [**App plan board (FigJam)**](https://www.figma.com/board/IVAoXOTs2tk2UjvuDXxuNv) | Product plan, screen map and idea mind maps. |

## 🎨 Design direction

Doozy should be **fun to use**: rounded cards, soft gradients, bouncy check animations and a bit of confetti when you win.

| Colour | Use |
|---|---|
| ![#14121C](https://img.shields.io/badge/-%2314121C-14121C) | Background (deep charcoal) |
| ![#8B5CF6](https://img.shields.io/badge/-%238B5CF6-8B5CF6) | Primary accent (violet) |
| ![#22C55E](https://img.shields.io/badge/-%2322C55E-22C55E) | Completed tasks, positive progress |
| ![#FBBF24](https://img.shields.io/badge/-%23FBBF24-FBBF24) | Rewards, achievements, streaks |

**Responsive layout:** bottom navigation and stacked cards on mobile, adaptive two-column layouts on tablet, and a left sidebar with a multi-column dashboard on desktop. The information architecture stays the same everywhere.

## 🧭 Screens

1. Welcome / Landing
2. Registration
3. Login
4. Onboarding (welcome, preferences, first goal, pick your pet)
5. Home: your pet in the middle, with today's tasks as check circles
6. Goals overview
7. Create goal (type → details → tasks → reward → who's in)
8. Goal details (solo, shared or versus)
9. Task details / edit task
10. Activity (calendar, streaks, history)
11. Rewards
12. Friends (friend list, invites, dares)
13. Profile & Settings (language, theme, notifications)

**Navigation:** Home · Goals · ➕ · Friends · Activity on mobile; Profile opens from your avatar. Desktop adds Rewards and Settings to the sidebar, with the pet card on top.

## 🌍 Languages

Doozy speaks **English** 🇬🇧 and **Hungarian** 🇭🇺 from day one.

- The language follows your device or browser settings and can be changed in Settings.
- Dates, numbers and relative times ("2 days left" / "2 nap van hátra") are localised.
- Translations live separately from the app logic.
- Your own goal and task names are never auto-translated.

## 🗺️ Roadmap

- [x] Product idea and UI/UX specification
- [x] [Planning board (FigJam)](https://www.figma.com/board/IVAoXOTs2tk2UjvuDXxuNv)
- [x] Visual design: [design system in Figma](https://www.figma.com/design/JUSDBU0ajAdpOzcPEJo4Wy) and [MVP screens](docs/design/README.md)
- [x] Choose the tech stack: [Expo, Laravel and PostgreSQL](docs/tech-stack.md)
- [ ] MVP: accounts, goals, tasks, dashboard, progress
- [ ] MVP: streaks, activity calendar, rewards, achievements
- [ ] MVP: the pet on Home
- [ ] MVP: friends, shared goals, versus challenges and dares
- [ ] English & Hungarian localisation
- [ ] Beta release on Web, iOS and Android
- [ ] Later: pet customisation

## 🤝 Contributing

Doozy is in the planning phase. Ideas and feedback are welcome: open an issue to share them.
