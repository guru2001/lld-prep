# ⚡ In-Memory Rate Limiter

An easy-to-plug, thread-safe token-bucket limiter implemented fully in Python.  
Perfect for prototyping distributed systems or preparing for LLD/system design interviews.

---

## 📚 Table of Contents
- [Introduction](#introduction)
- [Functional Requirements](#functional-requirements)
- [Non-Functional Requirements](#non-functional-requirements)
- [System Architecture](#system-architecture)
- [Class Design](#class-design)
- [Refill & Throttle Algorithm](#refill--throttle-algorithm)
- [Python Implementation](#python-implementation)
- [How to Run](#how-to-run)
- [Sample Session](#sample-session)
- [Future Enhancements](#future-enhancements)

---

## 🔐 Introduction

The limiter exposes a single class, `InMemoryRateLimiter`, that enforces per-key quotas with a refillable token bucket. It is ideal for:

- Throttling API calls per user or IP
- Adding fairness to worker queues
- Demonstrating concurrency primitives (locks + shared state)
- Bootstrapping a distributed rate-limiting story before moving to Redis or Redis Cluster

---

## ✅ Functional Requirements

1. Accept or reject a request based on a configured `rate_per_sec` and `capacity`.
2. Maintain independent buckets per logical key (e.g., `user:123`).
3. Refill tokens continuously over time rather than in discrete steps.
4. Support burst traffic up to the configured capacity.
5. Provide a simple boolean API: `allow_request(key) -> bool`.
6. Ensure thread-safety when multiple threads share the limiter instance.

---

## ⚙️ Non-Functional Requirements

1. **Consistency:** Per-key token counts must be updated atomically.
2. **Performance:** Lock contention kept minimal by short critical sections.
3. **Reliability:** Deterministic refill math avoids negative tokens or drift.
4. **Simplicity:** Minimal dependencies (core Python only).
5. **Extensibility:** Can be adapted to async contexts or external stores.

---

## 🏗️ System Architecture

- **Singleton Limiter:** `InMemoryRateLimiter` is instantiated once; repeated constructions reuse the same underlying object.
- **Token Buckets:** Each key maps to `(tokens, last_timestamp)` stored in an in-memory dictionary.
- **Synchronization Layer:** A `threading.Lock` guards concurrent updates.
- **Refill Logic:** Tokens grow according to elapsed time and configured rate, capped by bucket capacity.

---

## 🧱 Class Design

### `InMemoryRateLimiter`
- `rate`: tokens added per second.
- `capacity`: maximum burst size per key.
- `buckets`: `dict[key, (tokens, last_ts)]` snapshots.
- `lock`: protects `buckets` during updates.
- `allow_request(key)`: core API returning `True` when one token can be consumed.

---

## 🔄 Refill & Throttle Algorithm

1. Capture current timestamp.
2. Fetch bucket state (defaulting to full capacity on first use).
3. Compute elapsed time since last update and add `elapsed * rate` tokens.
4. Clamp tokens to `capacity`.
5. If `tokens >= 1`, consume one token and allow the request; otherwise block it.
6. Persist the updated `(tokens, timestamp)` pair.

This continuous-refill token bucket behaves smoothly under fluctuating load and tolerates short bursts without over-throttling.

---

## 🐍 Python Implementation

Key implementation highlights:

- Uses Python’s GIL-friendly `threading.Lock` for mutual exclusion.
- Singleton pattern avoids diverging limiter settings within a process.
- Clear demo block under `if __name__ == "__main__":` showcases bursts, waits, and refill behavior.

Full implementation lives in `rate_limiter.py`.

---

## ▶️ How to Run

```bash
cd /Users/guru/lld/dist_rate_limit
python3 rate_limiter.py
```

Adjust `rate_per_sec`, `capacity`, and `key` inside the `__main__` block to simulate different workloads.

---

## 📊 Sample Session

```
Burst of 12 requests (limit 10 tokens):
1 -> Allowed
...
12 -> Blocked
Sleeping for 1 second...
After refill:
1 -> Allowed
...
6 -> Blocked
```

The first burst consumes the 10-token capacity, the next two requests are denied, and after a one-second pause the bucket refills ~5 tokens before the second burst.

---

## 🔮 Future Enhancements

1. Export metrics (allowed vs blocked counts) per key.
2. Support sliding-window counters alongside token buckets.
3. Add async/await compatibility with `asyncio.Lock`.
4. Persist the bucket state in Redis or DynamoDB for multi-process deployments.
5. Implement leaky-bucket mode for smoother draining.

---

