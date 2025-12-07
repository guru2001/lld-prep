import threading
import queue
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
import sqlite3
from io import StringIO

# -----------------------------
# Log Level
# -----------------------------
class LogLevel(Enum):
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40
    FATAL = 50

# -----------------------------
# Log Message
# -----------------------------
@dataclass
class LogMessage:
    timestamp: str
    level: LogLevel
    message: str

# -----------------------------
# Formatter
# -----------------------------
class Formatter:
    def format(self, log_msg: LogMessage) -> str:
        raise NotImplementedError

class SimpleFormatter(Formatter):
    def format(self, log_msg: LogMessage) -> str:
        return f"[{log_msg.timestamp}] [{log_msg.level.name}] {log_msg.message}"

# -----------------------------
# Appenders
# -----------------------------
class Appender:
    def append(self, formatted_msg: str):
        raise NotImplementedError

class ConsoleAppender(Appender):
    def append(self, formatted_msg: str):
        print(formatted_msg)

class FileAppender(Appender):
    def __init__(self, filename: str):
        self.file = open(filename, "a", encoding="utf-8")
        self.lock = threading.Lock()

    def append(self, formatted_msg: str):
        with self.lock:
            self.file.write(formatted_msg + "\n")
            self.file.flush()

class DatabaseAppender(Appender):
    def __init__(self, db_file="logs.db"):
        self.lock = threading.Lock()

    def append(self, formatted_msg):
        timestamp, rest = formatted_msg.split("] [", 1)
        timestamp = timestamp.strip("[")
        level, message = rest.split("] ", 1)
        with self.lock:
            print("implement db")

class S3Appender(Appender):
    def __init__(self, bucket_name, object_name, aws_region="us-east-1"):
        self.bucket_name = bucket_name
        self.object_name = object_name
        self.lock = threading.Lock()
        self.buffer = StringIO()

    def append(self, formatted_msg):
        with self.lock:
            ## Implement s3
            print("implement s3")
# -----------------------------
# Logger Configuration
# -----------------------------
class LoggerConfig:
    def __init__(self, min_level=LogLevel.INFO, appenders=None, formatter=None):
        self.min_level = min_level
        self.appenders = appenders or [ConsoleAppender()]
        self.formatter = formatter or SimpleFormatter()

# -----------------------------
# Async Logger
# -----------------------------
class AsyncLogger:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, config: LoggerConfig):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(AsyncLogger, cls).__new__(cls)
                cls._instance._initialized = False
        return cls._instance

    def __init__(self, config: LoggerConfig):
        # Prevent re-initialization if instance already exists
        if self._initialized:
            return
        self.config = config
        self.queue = queue.Queue()
        self.worker = threading.Thread(target=self._process_queue, daemon=True)
        self.worker.start()
        self._initialized = True

    def _process_queue(self):
        while True:
            log_msg = self.queue.get()
            if log_msg is None:
                break
            formatted = self.config.formatter.format(log_msg)
            for appender in self.config.appenders:
                appender.append(formatted)
            self.queue.task_done()

    def log(self, level, message):
        if level.value < self.config.min_level.value:
            return
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.queue.put(LogMessage(timestamp, level, message))

    def debug(self, msg): self.log(LogLevel.DEBUG, msg)
    def info(self, msg): self.log(LogLevel.INFO, msg)
    def warning(self, msg): self.log(LogLevel.WARNING, msg)
    def error(self, msg): self.log(LogLevel.ERROR, msg)
    def fatal(self, msg): self.log(LogLevel.FATAL, msg)

    def shutdown(self):
        self.queue.put(None)
        self.worker.join()

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            raise Exception("Logger not initialized. Create an AsyncLogger first.")
        return cls._instance


# -----------------------------
# Usage Example
# -----------------------------
if __name__ == "__main__":
    file_appender = FileAppender("async_full.log")
    console_appender = ConsoleAppender()
    db_appender = DatabaseAppender("logs.db")
    s3_appender = S3Appender(bucket_name="my-bucket", object_name="logs/app.log")

    config = LoggerConfig(
        min_level=LogLevel.DEBUG,
        appenders=[console_appender, file_appender, db_appender],  # Add s3_appender if needed
        formatter=SimpleFormatter()
    )

    logger = AsyncLogger(config)

    # Multi-threaded logging
    def worker(thread_id):
        for i in range(5):
            logger.info(f"Thread {thread_id} -> message {i}")

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(3)]
    for t in threads: t.start()
    for t in threads: t.join()

    logger.fatal("All threads finished logging.")
    logger.shutdown()
