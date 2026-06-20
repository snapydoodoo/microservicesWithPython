# Module 6 — Reflection

**Team name**: _______________
**Branch**: `module-06/<team-name>`
**Submitted**: before Module 7 lesson

---

Answer the three questions below. There are no right or wrong answers — we are looking for your reasoning, not a textbook definition. A few honest sentences are worth more than a long generic paragraph.

---

## 1. The "why"

The gateway now validates every JWT before forwarding a request. Individual services no longer need to check identity themselves.

**What does centralising authentication at the gateway buy you?** What would the alternative look like — if every service validated tokens on its own?

Think about what happens when you need to rotate the secret key, or add a new service to the system.

> If every service validates tokens on its own, rotating the secret key means touching every service at once and deploying them in coordination. Adding a new service means remembering to implement auth in it from scratch. Centralising it at the gateway means there is one place to update when the key changes, and new services get authentication for free the moment they are registered in the routing table. The tradeoff is that the gateway becomes a critical single point -- if it goes down, everything goes down.

---

## 2. Your choice

When activity-service calls user-service internally, it uses a Machine-to-Machine (M2M) token — not a user's token.

**Why can't it just reuse the user's token that arrived in the original request?**

What would break, or what door would you accidentally leave open, if services passed user tokens between themselves?

> If activity-service forwards the user's token, it is impersonating the user on every internal call. That token carries the user's permissions, so activity-service could theoretically do anything that user is allowed to do across the entire system. It also means the internal call fails the moment the user's token expires, even if the service is doing legitimate background work. The M2M token has its own identity and role scoped specifically to service-to-service communication, so neither of those problems applies.

---

## 3. The tradeoff

The gateway and the auth-service share the same `SECRET_KEY` to verify tokens without making a network call on every request.

**What is the security risk of sharing this key?** What happens if it leaks?

And what would the alternative look like — verifying tokens by calling auth-service on every request instead? What does that cost you?

> If the key leaks, anyone who has it can mint valid tokens for any user and any role. There is no way to detect a forged token because it will look identical to a real one. The alternative is to call auth-service on every single request to verify the token centrally, which adds a network round-trip to every API call and makes auth-service a bottleneck that the entire system depends on. The shared key is faster but puts all the security weight on keeping that one secret safe.

---

*Keep this file. You will refer back to it during the oral presentation.*
