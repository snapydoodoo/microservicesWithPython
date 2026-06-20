# Module 3 — Reflection

**Team name**: _______________
**Branch**: `module-03/<team-name>`
**Submitted**: before Module 4 lesson

---

Answer the three questions below. There are no right or wrong answers — we are looking for your reasoning, not a textbook definition. A few honest sentences are worth more than a long generic paragraph.

---

## 1. The "why"

All client requests now go through the gateway. No client ever calls a service directly.

**Why does that single entry point exist? What would the client's life look like without it?**

Think about what the client would need to know and manage if it talked to each service on its own port.

> Without the gateway, the client has to know that users live on port 8001, games on 8002, activities on 8003. Every time a service moves or gets added, the client has to be updated. The gateway means the client knows exactly one address and one contract. Everything behind it can change ports, split into more services, or get replaced entirely without the client noticing.

---

## 2. Your choice

The activity-service makes two outbound calls: one to validate the user (with retry logic), one to fetch game data (with a null fallback if it fails).

**Why are these two calls treated differently? Why does one retry and the other just give up gracefully?**

What is the consequence for the user in each case if the downstream service is unavailable?

> Logging an activity for a user that doesn't exist would be bad data. If user-service is down, we'd rather fail the request and ask the client to try again than silently write garbage. The game enrichment is different — the activity is already valid data on its own. The user logged a session. That still happened whether or not we can fetch the game title right now. Failing the whole request over missing metadata would be worse than returning null.

---

## 3. The tradeoff

Every time a client creates an activity, three services are involved synchronously. They all have to be running, healthy, and fast.

**What is the systemic risk of chaining synchronous calls like this?**

What happens to the user experience if the slowest service in the chain takes 3 seconds to respond?

> The whole chain waits. If user-service takes 3 seconds, the client waits 3 seconds before activity-service even starts. The total response time stacks up across every hop. One slow service poisons the entire request. In a monolith that would be one slow function call you can profile and fix. Here it crosses a network boundary, and if it degrades gradually rather than failing outright, it's much harder to catch.

---

*Keep this file. You will refer back to it during the oral presentation.*
