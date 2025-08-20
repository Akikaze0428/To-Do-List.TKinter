class Task:
    def __init__(self, task_data):
        # タスクの初期化
        self.deleted = False
        self.time = task_data["time"]
        self.title = task_data["title"]
        self.content = task_data["content"]

    def mark_as_deleted(self):
        # タスクを削除済みとしてマーク
        self.deleted = True

class TaskManager:
    def __init__(self):
        # タスクリストの初期化
        self.tasks = []

    def add_task(self, task_data):
        # 新しいタスクをタスクリストに追加
        new_task = Task(task_data)
        self.tasks.append(new_task)

    def delete_task(self, task):
        # 指定されたタスクを削除
        task.mark_as_deleted()