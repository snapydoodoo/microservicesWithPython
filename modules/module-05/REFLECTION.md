# Module 5 — Reflection

**Team name**: _______________
**Branch**: `module-05/<team-name>`
**Submitted**: before Module 6 lesson

---

Answer the three questions below. There are no right or wrong answers — we are looking for your reasoning, not a textbook definition. A few honest sentences are worth more than a long generic paragraph.

---

## 1. The "why"

The game-service now has two models for the same data: SQLite for writes, Redis for reads. They store the same games in two different shapes.

**Why go through the trouble of maintaining two representations of the same data?**

Think about what kind of queries each model is optimised for, and what would happen if you tried to use the write model for high-traffic read operations.

> SQLite is built for writes that need to be correct — transactions, constraints, joins. It is not built for thousands of concurrent reads per second. Redis is a key-value store that lives in memory and can return a result in under a millisecond with no query planning involved. If you hit SQLite for every game summary on a busy platform, you will see it slow down fast. The two models exist because reads and writes have fundamentally different performance requirements.

---

## 2. Your choice

The logging-service checks GDPR consent before recording any activity. If a user has not opted in, the log is silently dropped.

**What does this consent check force you to accept about your data?** It is incomplete by design — some activities will never be recorded.

From a system design perspective: where is the right place to enforce this rule — in the logging-service, in the activity-service, or at the gateway? Why?

> It forces you to accept that your logs will have gaps and that is the correct outcome, not a bug. The right place to enforce it is in the logging-service, not earlier. If you enforce it at the gateway or in activity-service, you are mixing a data storage compliance rule into services that have nothing to do with data storage. The logging-service is the only one that knows what it is about to write, so it is the only one with the right context to decide whether it should.

---

## 3. The tradeoff

With CQRS, your write model and read model can drift out of sync — a game is updated in SQLite but the Redis projection still shows the old data.

**In what scenario does this inconsistency matter to the user? In what scenario is it completely acceptable?**

Is there a class of applications where eventual consistency is never acceptable? What are they?

> It matters if a user just updated a game's title and then immediately hits the summary endpoint and still sees the old name. That is a visible inconsistency and it erodes trust. It is completely acceptable for a "trending games" widget or a recommendation feed where the data being one minute stale makes no practical difference. It is never acceptable in financial systems, medical records, or anything where acting on stale data has real consequences — a stale account balance or an outdated medication dosage is not an acceptable tradeoff.

---

*Keep this file. You will refer back to it during the oral presentation.*
