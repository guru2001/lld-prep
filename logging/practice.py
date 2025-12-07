from enum import Enum
from dataclasses import dataclass
from datetime import datetime
import threading

class LogLevel(Enum):
    INFO = 10
    DEBUG = 20
    WARN = 30
    ERROR = 40

@dataclass
class LogMessage:
    timestamp: str
    level: LogLevel
    message: str

class Formatter:
    def format(self, log_msg: LogMessage) -> str:
        pass

class SimpleFormatter:
    def format(self, log_msg: LogMessage) -> str:
        return f"[{log_msg.timestamp}] [{log_msg.level.name}] {log_msg.message}"

class Appender:
    def append(self, formatted_msg: str):
        raise NotImplementedError

class FileAppender:
    def __init__(self, filename: str):
        self.file = open(filename, "a", encoding="utf-8")
        self.lock = threading.Lock()

    def append(self, formatted_msg: str):
        with self.lock:
            self.file.write(formatted_msg + "\n")
            self.file.flush()    

class Logger:
    def __init__(self, appender, formatter):
        self.appender = appender
        self.formatter = formatter

    def log(self, level, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_msg = LogMessage(timestamp=timestamp, level=level, message=message)
        formatted_msg = self.formatter.format(log_msg)
        self.appender.append(formatted_msg)

