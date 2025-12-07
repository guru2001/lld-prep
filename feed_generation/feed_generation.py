from collections import defaultdict
from datetime import datetime
import asyncio
# -------------------- ENTITY CLASSES --------------------

class User:
    def __init__(self, user_id: int, name: str):
        self.user_id = user_id
        self.name = name

    def follow(self, other_user):
        FollowService.follow(self.user_id, other_user.user_id)

    def create_post(self, message: str, media_link: str = None):
        return PostService.create_post(self.user_id, message, media_link)

    def get_feed(self):
        return FeedService.get_feed(self.user_id)

    def __repr__(self):
        return f"User({self.user_id}, {self.name})"


class Post:
    def __init__(self, post_id: int, user_id: int, message: str, media_link: str = None):
        self.post_id = post_id
        self.user_id = user_id
        self.message = message
        self.media_link = media_link
        self.timestamp = datetime.now()

    def __repr__(self):
        return f"Post({self.post_id}, User={self.user_id}, Msg='{self.message}')"


# -------------------- SERVICE CLASSES --------------------

class FollowService:
    followers_map = defaultdict(set)   # user_id → set of followers
    following_map = defaultdict(set)   # user_id → set of followees

    @classmethod
    def follow(cls, follower_id: int, followee_id: int):
        cls.followers_map[followee_id].add(follower_id)
        cls.following_map[follower_id].add(followee_id)
        print(f"User {follower_id} followed User {followee_id}")

    @classmethod
    def get_followers(cls, user_id: int):
        return cls.followers_map[user_id]

    @classmethod
    def get_following(cls, user_id: int):
        return cls.following_map[user_id]


class PostService:
    posts = {}

    @classmethod
    async def create_post(cls, user_id: int, message: str, media_link: str = None):
        async with cls._lock:
            post_id = len(cls.posts) + 1
            post = Post(post_id, user_id, message, media_link)
            cls.posts[post_id] = post
        asyncio.create_task(NotificationService.notify_followers(user_id, post))
        return post

    @classmethod
    def delete_post(cls, post_id: int):
        if post_id in cls.posts:
            del cls.posts[post_id]
            print(f"Post {post_id} deleted.")


class NotificationService:
    @staticmethod
    def notify_followers(user_id: int, post: Post):
        followers = FollowService.get_followers(user_id)
        for follower in followers:
            print(f"Notify User {follower}: New post from {user_id} - {post.message}")


class FeedService:
    @staticmethod
    def get_feed(user_id: int):
        followees = FollowService.get_following(user_id)
        feed_posts = [
            post for post in PostService.posts.values()
            if post.user_id in followees
        ]
        feed_posts.sort(key=lambda p: p.timestamp, reverse=True)
        return feed_posts


# -------------------- DEMO --------------------
if __name__ == "__main__":
    # Create users
    u1 = User(1, "Alice")
    u2 = User(2, "Bob")
    u3 = User(3, "Charlie")

    # Follow relationships
    u2.follow(u1)  # Bob follows Alice
    u3.follow(u1)  # Charlie follows Alice

    # Alice creates posts
    u1.create_post("Hello world!")
    u1.create_post("Another update!")

    # Bob views his feed
    feed = u2.get_feed()
    print(f"\nBob's Feed:")
    for post in feed:
        print(post)
