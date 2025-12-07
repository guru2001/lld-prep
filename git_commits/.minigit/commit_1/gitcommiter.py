import os
import shutil
import json
from datetime import datetime

# -----------------------------
# File Manager (SRP)
# -----------------------------
class FileManager:
    def save_snapshot(self, source_dir, dest_dir):
        os.makedirs(dest_dir, exist_ok=True)
        for f in os.listdir(source_dir):
            if f.startswith(".minigit"):
                continue
            if os.path.isfile(f):
                shutil.copy2(f, dest_dir)

    def restore_snapshot(self, snapshot_dir, target_dir):
        # Clear current files
        for f in os.listdir(target_dir):
            if f.startswith(".minigit"):
                continue
            if os.path.isfile(f):
                os.remove(f)
        # Restore from snapshot
        for f in os.listdir(snapshot_dir):
            shutil.copy2(os.path.join(snapshot_dir, f), target_dir)

# -----------------------------
# Commit Model (Memento Pattern)
# -----------------------------
class Commit:
    def __init__(self, commit_id, message, timestamp):
        self.id = commit_id
        self.message = message
        self.timestamp = timestamp

# -----------------------------
# Repository (Command Pattern)
# -----------------------------
class Repository:
    def __init__(self, repo_dir=".minigit", file_manager=None):
        self.repo_dir = repo_dir
        self.commits_file = os.path.join(repo_dir, "commits.json")
        self.file_manager = file_manager or FileManager()
        self._init_repo()

    # Initialize repo
    def _init_repo(self):
        os.makedirs(self.repo_dir, exist_ok=True)
        if not os.path.exists(self.commits_file):
            with open(self.commits_file, "w") as f:
                json.dump([], f)

    # Get / save commits
    def _get_commits(self):
        with open(self.commits_file, "r") as f:
            return json.load(f)

    def _save_commits(self, commits):
        with open(self.commits_file, "w") as f:
            json.dump(commits, f, indent=4)

    # -----------------------------
    # Commands
    # -----------------------------
    def commit(self, message):
        commits = self._get_commits()
        commit_id = len(commits) + 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        snapshot_dir = os.path.join(self.repo_dir, f"commit_{commit_id}")
        self.file_manager.save_snapshot(".", snapshot_dir)
        commits.append({"id": commit_id, "message": message, "timestamp": timestamp})
        self._save_commits(commits)
        print(f"[Commit {commit_id}] {message}")

    def revert(self, commit_id):
        snapshot_dir = os.path.join(self.repo_dir, f"commit_{commit_id}")
        if not os.path.exists(snapshot_dir):
            print("Commit not found")
            return
        self.file_manager.restore_snapshot(snapshot_dir, ".")
        print(f"Reverted to commit {commit_id}")
    
    def reset(self, commit_id, mode="hard"):
        commits = self._get_commits()
        total_commits = len(commits)

        if commit_id > total_commits:
            print("Commit ID too high")
            return

        if mode == "hard":
            # Delete future snapshots
            for i in range(commit_id + 1, total_commits + 1):
                snapshot_dir = os.path.join(self.repo_dir, f"commit_{i}")
                if os.path.exists(snapshot_dir):
                    shutil.rmtree(snapshot_dir)

        # Truncate commit history (move branch pointer)
        commits = commits[:commit_id]
        self._save_commits(commits)

        if mode == "hard":
            # Restore files from snapshot
            if commit_id == 0:
                for f in os.listdir("."):
                    if f.startswith(".minigit"):
                        continue
                    if os.path.isfile(f):
                        os.remove(f)
            else:
                snapshot_dir = os.path.join(self.repo_dir, f"commit_{commit_id}")
                self.file_manager.restore_snapshot(snapshot_dir, ".")
            print(f"Hard reset to commit {commit_id}")
        else:
            # Soft reset: files unchanged, snapshots intact
            print(f"Soft reset to commit {commit_id} (files unchanged, snapshots intact)")

# -----------------------------
# Usage Example
# -----------------------------
if __name__ == "__main__":
    repo = Repository()

    # Create commits
    repo.commit("Initial commit")
    repo.commit("Second commit")

    # Revert to first commit (restores files)
    repo.revert(1)

    # Soft reset to first commit (prunes history, keeps files)
    repo.reset(1, mode="soft")

    # Hard reset to first commit (prunes history, restores files)
    repo.reset(1, mode="hard")
