# Module 4 — Reflection

**Team name**: _______________
**Branch**: `module-04/<team-name>`
**Submitted**: before Module 5 lesson

---

Answer the three questions below. There are no right or wrong answers — we are looking for your reasoning, not a textbook definition. A few honest sentences are worth more than a long generic paragraph.

---

## 1. The "why"

In Module 3, services called each other directly over HTTP. Now activity-service drops a message into a broker and moves on — it never waits for a reply.

**What does the activity-service gain by not waiting? And what does the notification-service gain by consuming at its own pace?**

Think about what happens under load, or when notification-service is temporarily down.

> activity-service finishes in milliseconds regardless of what happens next. If a thousand users log activities at the same time, the messages queue up and notification-service works through them in order. Without the broker, activity-service would be blocked waiting for notification-service on every single request, and if notification-service went down, activity creation would start failing too. The broker decouples their uptime entirely.

---

## 2. Your choice

In Module 3 you already knew how to call another service directly over HTTP — you did it for user validation and game enrichment.

**Why not use the same approach for notifications? What does introducing a broker give you that a direct HTTP call doesn't?**

Think about what happens if notification-service is slow, or crashes mid-message.

> With a direct HTTP call, a slow notification-service makes every activity request slow, and a crashed notification-service means every activity request fails. Neither of those is acceptable for something that is not part of saving the activity. The broker holds the message even if notification-service is down, and delivers it when the service comes back. The activity request already returned a 201 before any of that happened.

---

## 3. The tradeoff

With synchronous REST, you get an immediate answer: success or failure. With async messaging, the activity is saved and the message is sent — but you have no idea if the notification was ever delivered.

**How would a user know if their notification was never sent? How would you know as a developer?**

What visibility do you lose when you go async?

> The user would never know unless they noticed the notification never arrived, which they might not even check. As a developer you lose the immediate feedback loop. You have to instrument the consumer side, monitor queue depth, and add dead-letter queues to catch messages that were never processed. In a sync call you get a 500 and you know something broke. Here the publisher returns success and the failure happens somewhere downstream with no one watching.

---

*Keep this file. You will refer back to it during the oral presentation.*
