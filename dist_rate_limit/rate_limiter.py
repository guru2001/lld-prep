from threading import Lock
import time

class InMemoryRateLimiter:
    _instance = None

    def __new__(cls, rate_per_sec: float, capacity: int):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.rate = rate_per_sec
            cls._instance.capacity = capacity
            cls._instance.buckets = {}   # key -> (tokens, last_ts)
            cls._instance.lock = Lock()
        return cls._instance

    def allow_request(self, key: str) -> bool:
        now = time.time()
        with self.lock:
            tokens, last_ts = self.buckets.get(key, (self.capacity, now))
            elapsed = now - last_ts
            tokens = min(self.capacity, tokens + elapsed * self.rate)
            allowed = False
            if tokens >= 1:
                tokens -= 1
                allowed = True
            self.buckets[key] = (tokens, now)
        return allowed

if __name__ == "__main__":
    limiter = InMemoryRateLimiter(rate_per_sec=5, capacity=10)
    key = "user:123"

    print("Burst of 12 requests (limit 10 tokens):")
    for i in range(12):
        print(i + 1, "->", "Allowed" if limiter.allow_request(key) else "Blocked")

    print("Sleeping for 1 second...")
    time.sleep(1)

    print("After refill:")
    for i in range(6):
        print(i + 1, "->", "Allowed" if limiter.allow_request(key) else "Blocked")
