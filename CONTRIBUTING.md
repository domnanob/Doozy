# Working on Doozy

Every change starts from a ticket (a GitHub issue) and reaches `main` through a pull request that closes it.

## The flow

1. **Pick a ticket** from the current milestone in [Issues](https://github.com/domnanob/doozy/issues) (milestones M0 to M5 follow the development plan). No ticket yet? Create one with the *Feature or task* or *Bug* template.
2. **Branch from `main`**, named after the ticket number and a short name:
   ```sh
   git switch main && git pull
   git switch -c 12-goals-api
   ```
3. **Commit with the ticket number** at the start of the message:
   ```sh
   git commit -m "#12 Add GET /api/goals with progress"
   ```
   GitHub links every such commit to the ticket.
4. **Push and open a pull request.** The template starts with `Closes #`; fill in the number. The *Ticket check* workflow fails if the PR links no ticket.
5. **Merge when CI is green.** The ticket closes by itself on merge.

## Labels

| Label | Use |
|---|---|
| `enhancement` | New feature or behaviour |
| `bug` | Something broken |
| `chore` | Setup and maintenance, no user-facing change |
| `documentation` | Docs only |
| `area: api`, `area: app`, `area: infra`, `area: design` | Which part of the repo |
| `epic` | A milestone-sized ticket; split it into smaller tickets when its milestone starts |

## Size

Keep a ticket to about a day of work or less. If it grows, split it and link the parts from the original ticket.
