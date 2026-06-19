# Module 1 — Reflection

**Team name**: joseph
**Branch**: `module-01/joseph`
**Submitted**: before Module 2 lesson

---

Answer the three questions below. There are no right or wrong answers — we are looking for your reasoning, not a textbook definition. A few honest sentences are worth more than a long generic paragraph.

---

## 1. The "why"

You started from a painful monolith. Now you're splitting it into separate services.

**What concrete problem does that split solve: and for whom?**

Think about it from three angles: the developer who has to change code, the team that has to deploy it, and the user who has to live with its failures. You don't need to cover all three, pick the one that felt most real to you today.

> The one that felt most real is failure isolation for the user. In a monolith, if the notification logic crashes say a bad query or a memory leak — it takes down the whole thing, including the game catalogue and user profiles. Users shouldn't lose their feed because a background mailer went sideways. Splitting services means that failure stays contained: notification-service goes down and users just stop getting pings, they don't get a 500 on the homepage.

---

## 2. Your choice

Look at your service map. Every arrow between two services is a decision someone made.

**Pick one boundary, one place where you decided service A should not be part of service B. Explain why that line exists.**

What would break, slow down, or become harder to manage if you merged those two services back together?

> We kept activity-service separate from game-service. Game-service is the catalogue it's a stable source of truth for what games exist. Activity-service is user behavior what people play, when, how long. If you merge them, you now have one service that has to scale for both catalogue reads and high-frequency activity writes. They have completely different load profiles. Separating them also means the game catalogue team and the engagement team can deploy independently without stepping on each other.

---

## 3. The tradeoff

Microservices solve the monolith's problems. But they create new ones.

**Name one thing that was simpler in the monolith and is now harder in your distributed design.**

No need to solve it: just name it honestly. This is exactly the tension the rest of the course is about.

> Tracing errors. In a monolith you get one stack trace and it tells you exactly what went wrong. Here, activity-service calls game-service over HTTP, which fires a RabbitMQ event to logging-service, and somewhere in that chain something fails silently. You have to piece together logs across three separate processes to figure out what happened and that's assuming everything is even logging in the first place.

---

_Keep this file. You will refer back to it during the oral presentation._
