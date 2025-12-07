import time
import heapq
import threading
from concurrent.futures import ThreadPoolExecutor
from enum import Enum


class JobType(Enum):
    ONE_TIME = 1
    FIXED_DELAY = 2
    FIXED_RATE = 3


class ScheduledJob:
    def __init__(self, task, next_run, job_type, interval=None):
        self.task = task
        self.next_run = next_run
        self.job_type = job_type
        self.interval = interval       # used for fixed delay / rate
        self.cancelled = False

    def __lt__(self, other):
        return self.next_run < other.next_run


class JobScheduler:
    def __init__(self, workers=4):
        self.lock = threading.Lock()
        self.pq = []                           # min-heap
        self.executor = ThreadPoolExecutor(max_workers=workers)
        self.scheduler_thread = threading.Thread(target=self._run, daemon=True)
        self.running = True
        self.scheduler_thread.start()

    def schedule_at_fixed_time(self, task, timestamp):
        job = ScheduledJob(task, timestamp, JobType.ONE_TIME)
        with self.lock:
            heapq.heappush(self.pq, job)
        return job

    def schedule_with_fixed_delay(self, task, initial_delay, delay):
        run_time = time.time() + initial_delay
        job = ScheduledJob(task, run_time, JobType.FIXED_DELAY, interval=delay)
        with self.lock:
            heapq.heappush(self.pq, job)
        return job

    def schedule_at_fixed_rate(self, task, initial_delay, rate):
        run_time = time.time() + initial_delay
        job = ScheduledJob(task, run_time, JobType.FIXED_RATE, interval=rate)
        with self.lock:
            heapq.heappush(self.pq, job)
        return job

    def cancel(self, job):
        job.cancelled = True

    def _run(self):
        while self.running:
            with self.lock:
                if not self.pq:
                    next_sleep = 0.1
                else:
                    job = self.pq[0]
                    now = time.time()
                    if job.next_run > now:
                        next_sleep = job.next_run - now
                    else:
                        next_sleep = 0

            if next_sleep > 0:
                time.sleep(next_sleep)
                continue

            with self.lock:
                if not self.pq:
                    continue
                job = heapq.heappop(self.pq)

            if job.cancelled:
                continue

            # Execute the task
            self.executor.submit(self._run_job, job)

    def _run_job(self, job):
        job.task()

        if job.job_type == JobType.FIXED_DELAY:
            job.next_run = time.time() + job.interval
        elif job.job_type == JobType.FIXED_RATE:
            job.next_run += job.interval
        else:
            return  # one-time job

        # Reschedule repeating jobs
        with self.lock:
            if not job.cancelled:
                heapq.heappush(self.pq, job)


# -------------------------------
# Example usage (for interviewer)
# -------------------------------

if __name__ == "__main__":
    scheduler = JobScheduler()

    # Run once at specific timestamp
    scheduler.schedule_at_fixed_time(
        lambda: print("Run at fixed time:", time.time()),
        time.time() + 3
    )

    # Fixed delay: run every 2 seconds *after finishing*
    scheduler.schedule_with_fixed_delay(
        lambda: (print("Fixed delay:", time.time()), time.sleep(1)),
        initial_delay=1,
        delay=2
    )

    # Fixed rate: run every 2 seconds (regardless of task duration)
    scheduler.schedule_at_fixed_rate(
        lambda: (print("Fixed rate:", time.time()), time.sleep(1)),
        initial_delay=1,
        rate=2
    )

    time.sleep(15)

