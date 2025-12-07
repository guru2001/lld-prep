import time
import threading
from collections import defaultdict


class Message:
    def __init__(self, offset: int, key: str, value: str, timestamp=None):
        self.offset = offset
        self.key = key
        self.value = value
        self.timestamp = timestamp or time.time()

    #The __repr__ method defines the string representation of a Message object.
    def __repr__(self):
        return f"<Message offset={self.offset}, key={self.key}, value={self.value}>"


class Partition:
    def __init__(self, partition_id: int):
        self.partition_id = partition_id
        self.messages = []
        self.lock = threading.Lock()

    def add_message(self, key: str, value: str):
        with self.lock:
            offset = len(self.messages)
            msg = Message(offset, key, value)
            self.messages.append(msg)
            return msg

    def get_messages(self, offset: int, count: int):
        with self.lock:
            return self.messages[offset: offset + count]


class Topic:
    def __init__(self, name: str, num_partitions: int):
        self.name = name
        self.partitions = [Partition(i) for i in range(num_partitions)]

    def get_partition(self, key: str):
        """Simple hash partitioner."""
        idx = hash(key) % len(self.partitions)
        return self.partitions[idx]

    def add_message(self, key: str, value: str):
        partition = self.get_partition(key)
        return partition.add_message(key, value)

    def get_messages(self, partition_id: int, offset: int, count: int):
        return self.partitions[partition_id].get_messages(offset, count)


class TopicManager:
    def __init__(self):
        self.topics = {}

    def create_topic(self, name: str, num_partitions: int):
        if name in self.topics:
            raise ValueError("Topic already exists")
        topic = Topic(name, num_partitions)
        self.topics[name] = topic
        return topic

    def get_topic(self, name: str):
        if name not in self.topics:
            raise ValueError("Topic not found")
        return self.topics[name]

    def delete_topic(self, name: str):
        if name in self.topics:
            del self.topics[name]

    def list_topics(self):
        return list(self.topics.keys())


class Publisher:
    def __init__(self, topic_manager: TopicManager, id: str):
        self.id = id
        self.topic_manager = topic_manager

    def publish(self, topic_name: str, key: str, message: str):
        topic = self.topic_manager.get_topic(topic_name)
        msg = topic.add_message(key, message)
        print(f"[Publisher-{self.id}] Published to {topic_name}: {msg}")
        return msg


class Consumer:
    def __init__(self, topic_manager: TopicManager, id: str):
        self.id = id
        self.topic_manager = topic_manager
        self.offsets = defaultdict(int)

    def subscribe(self, topic_name: str):
        if topic_name not in self.topic_manager.topics:
            raise ValueError("Topic not found")
        self.offsets[topic_name] = 0
        print(f"[Consumer-{self.id}] Subscribed to {topic_name}")

    def poll(self, topic_name: str, partition_id: int = 0, count: int = 1):
        topic = self.topic_manager.get_topic(topic_name)
        offset = self.offsets[topic_name]
        messages = topic.get_messages(partition_id, offset, count)
        self.offsets[topic_name] += len(messages)
        return messages

    def commit_offset(self, topic_name: str, offset: int):
        self.offsets[topic_name] = offset


if __name__ == "__main__":
    tm = TopicManager()
    tm.create_topic("orders", 3)

    pub = Publisher(tm, "P1")
    pub.publish("orders", "user1", "Order #101 created")
    pub.publish("orders", "user2", "Order #102 created")

    cons = Consumer(tm, "C1")
    cons.subscribe("orders")

    msgs = cons.poll("orders", partition_id=0, count=2)
    print("[Consumer] Received:", msgs)
