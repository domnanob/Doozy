# 🎨 Doozy screen designs (MVP)

These are the MVP screen designs for **Doozy: Milestone tracking app**. They use the same design system as the [Figma design file](https://www.figma.com/design/JUSDBU0ajAdpOzcPEJo4Wy), which holds the colour, spacing and type tokens and the first components.

> The Figma file reached the Figma Starter plan's tool-call limit, so the remaining screens are drawn here as SVGs. They can be moved into Figma once there's room on the plan.

## Design system at a glance

| Token | Value | Use |
|---|---|---|
| `bg/base` | `#14121C` | App background (deep charcoal) |
| `bg/surface` | `#1E1B2A` | Cards |
| `bg/elevated` | `#2A2639` | Inputs, icon tiles, tracks |
| `accent/violet` | `#8B5CF6` → `#A855F7` | Primary actions, active nav ("Violet Pop" gradient) |
| `success/green` | `#22C55E` → `#A3E635` | Completed tasks, progress ("Victory") |
| `reward/gold` | `#FBBF24` → `#FB923C` | Rewards, streaks, achievements ("Treasure") |
| `danger/red` | `#F43F5E` | Overdue, errors, high priority |

**Type:** Fredoka (round, playful) for headlines and numbers, Nunito for body text. Both support Hungarian accents (ő, ű).
**Shape:** 16 to 28 px rounded cards, pill buttons and chips, 4/8/12/16/24/32 spacing scale.
**Fun bits:** confetti on wins, glow on primary and reward buttons, a "+1 🔥" on completed tasks, a celebration screen when a goal is done.

## 📱 Mobile (390 × 844)

| | | |
|:-:|:-:|:-:|
| <img src="mobile/01-welcome.svg" width="230"><br><sub>01 Welcome</sub> | <img src="mobile/02-registration.svg" width="230"><br><sub>02 Registration (inline validation)</sub> | <img src="mobile/03-login.svg" width="230"><br><sub>03 Login (error state)</sub> |
| <img src="mobile/04-onboarding-preferences.svg" width="230"><br><sub>04 Onboarding: preferences</sub> | <img src="mobile/04b-onboarding-first-goal.svg" width="230"><br><sub>04 Onboarding: first goal</sub> | <img src="mobile/05c-home-pet.svg" width="230"><br><sub>05 Home: the pet in focus</sub> |
| <img src="mobile/05b-home-empty.svg" width="230"><br><sub>05 Home: empty state with the pet</sub> | <img src="mobile/06-goals-overview.svg" width="230"><br><sub>06 Goals overview</sub> | <img src="mobile/07a-create-goal-type.svg" width="230"><br><sub>07 Create goal: type</sub> |
| <img src="mobile/07b-create-goal-tasks.svg" width="230"><br><sub>07 Create goal: tasks</sub> | <img src="mobile/07c-create-goal-reward.svg" width="230"><br><sub>07 Create goal: reward</sub> | <img src="../images/goal-details.svg" width="230"><br><sub>08 Goal details</sub> |
| <img src="mobile/08b-goal-completed.svg" width="230"><br><sub>08 Goal completed 🎉</sub> | <img src="mobile/09-task-details.svg" width="230"><br><sub>09 Task details</sub> | <img src="../images/activity-calendar.svg" width="230"><br><sub>10 Activity</sub> |
| <img src="mobile/11-rewards.svg" width="230"><br><sub>11 Rewards</sub> | <img src="mobile/12-profile-settings.svg" width="230"><br><sub>12 Profile & settings (EN/HU)</sub> | |

## 🖥️ Desktop (1440 × 900)

Left sidebar navigation (Home, My Goals, Activity, Rewards, Profile, Settings) with a streak widget, and a multi-column layout.

<img src="desktop/01-desktop-home.svg" width="100%">
<p align="center"><sub>Home: the pet in its room, today's tasks and friends beside it</sub></p>

<img src="desktop/02-desktop-goals.svg" width="100%">
<p align="center"><sub>My Goals</sub></p>

<img src="desktop/03-desktop-goal-details.svg" width="100%">
<p align="center"><sub>Goal details</sub></p>

## 🤝 Friends, challenges and the pet

The second wave of MVP screens: the pet on Home, friends, shared goals, versus challenges and dares. They follow the rules in the [database README](../database/README.md#goal-modes).

**Navigation change:** the mobile tab bar becomes Home · Goals · ➕ · Friends · Activity, and Profile opens from the avatar on Home. The desktop sidebar gets a Friends item between My Goals and Activity, and its bottom card shows the pet on every page except Home, where the pet is already the centre.

### 📱 Mobile

| | | |
|:-:|:-:|:-:|
| <img src="mobile/04c-pick-pet.svg" width="230"><br><sub>04c Pick your pet (first visit to Home)</sub> | <img src="mobile/05e-home-pet-sad.svg" width="230"><br><sub>05e Home when the pet is sad</sub> | <img src="mobile/05d-pet-moods.svg" width="230"><br><sub>05d The pet's four moods and their rules</sub> |
| <img src="mobile/07d-create-goal-who.svg" width="230"><br><sub>07d Create goal: who's in? (new first step)</sub> | <img src="mobile/13-friends.svg" width="230"><br><sub>13 Friends: invites, requests, friends</sub> | <img src="mobile/15-shared-goal.svg" width="230"><br><sub>15 Shared goal: per-person progress and ticks</sub> |
| <img src="mobile/16-versus.svg" width="230"><br><sub>16 Versus challenge</sub> | <img src="mobile/17-dare-invite.svg" width="230"><br><sub>17 Dare invite: accept or decline</sub> | <img src="mobile/18-versus-won.svg" width="230"><br><sub>18 Versus won 🏆</sub> |

### 🖥️ Desktop

<img src="desktop/05-desktop-friends.svg" width="100%">
<p align="center"><sub>Friends: invites, friends, requests and running challenges</sub></p>

<img src="desktop/06-desktop-versus.svg" width="100%">
<p align="center"><sub>Versus challenge details</sub></p>

<img src="desktop/07-desktop-shared-goal.svg" width="100%">
<p align="center"><sub>Shared goal details</sub></p>

### Design notes

- **Home is the pet's room.** The pet sits in the middle and reacts to your tasks: the room is warm and full of confetti when it's happy, and dark and rainy when it's sad. Checks under it count today's tasks, side buttons open Cheers from friends, Rewards, the trophy Shelf and Style (customisation, coming later), and today's next tasks sit in a sheet at the bottom.
- **The pet** is drawn from shapes in `src/social.py` (corgi, fox, cat, dog, panda, bunny × happy, okay, sad, sick; the corgi is the example pet), so a designer can replace it with real illustrations later without changing the layouts.
- **"Everyone" tasks** show one avatar per member with a green dot when that person has ticked it. Assigned tasks show a single checkbox and an assignee pill.
- **Gold always means reward**, also for shared rewards and versus prizes. **Pink marks friends' actions** (invites, dares, the rival in a versus).
- **Versus and dare tasks are locked** once the challenge starts, and the screens say so.

## Editing the designs

The SVGs are generated by small Python scripts in [`src/`](src). Change a colour or a screen there and run:

```sh
cd docs/design/src && python3 mobile.py && python3 desktop.py && python3 social.py
```

GitHub shows SVGs with system fonts. Install Fredoka and Nunito locally to see the intended typography.
