# Module 2 — Reflection

**Team name**: snapydoodoo
**Branch**: `module-02/snapydoodoo`
**Submitted**: before Module 3 lesson

---

Answer the three questions below. There are no right or wrong answers — we are looking for your reasoning, not a textbook definition. A few honest sentences are worth more than a long generic paragraph.

---

## 1. The "why"

You built a service with distinct layers: models, schemas, repository, service, and routes — each with a single responsibility.

**Why not just put everything in one file and call it done?**

Think about what happens six months later when someone new joins the team, or when you need to swap SQLite for PostgreSQL. What does the layered structure protect you from?

> If everything is in one file, swapping SQLite for PostgreSQL means hunting through endpoint handlers to find the raw SQL scattered between business logic and HTTP response code. With the layered structure, only database.py and repository.py need to change the service and routes have no idea what database engine is running underneath. A new team member can also read routes.py and understand the API surface without needing to understand how data is stored. The layers make each concern independently replaceable.

---

## 2. Your choice

Each service owns its data exclusively — no other service is allowed to touch its database directly.

**Pick one entity your service owns (e.g. `User`, `Game`). What would go wrong if another service could write to that table directly?**

Give a concrete scenario, not a general principle.

> If activity-service could write directly to the games table, it might insert a game record with a missing genre or a null title to satisfy its own foreign key bypassing the validation in game-service's service layer entirely. game-service would then serve that malformed record to clients and have no way of knowing where the bad data came from or when it got in. The service boundary is the only thing guaranteeing that every record in games.db was created through the validation path.

---

## 3. The tradeoff

You now have models, schemas, a repository, a service, and routes — five layers for what is essentially a CRUD service.

**For a system this small, what is the cost of all this structure?**

And at what point does the complexity start to pay off? Where is the tipping point?

> The cost is real: five files to navigate for what is a few database calls. For a one-person weekend project, it is overkill. The tipping point is when more than one person is working on it, or when the service needs to be tested in isolation. At that point the layers start earning their keep you can mock the repository in tests without a real database, and two developers can work on routes and business logic simultaneously without stepping on each other.

---

*Keep this file. You will refer back to it during the oral presentation.*
