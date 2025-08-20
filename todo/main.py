import json
from task import TaskManager
from ui import UIManager

# データの読み込み（ファイルが無い場合は空でスタート）
try:
    with open("data.json", mode='r', encoding='utf-8') as json_file:
        data = json.load(json_file)
except FileNotFoundError:
    data = []  # ファイルがない場合は空リストで初期化

# タスクマネージャーに読み込んだデータを追加
task_manager = TaskManager()
for task_data in data:
    task_manager.add_task(task_data)

# UI 起動
ui = UIManager(task_manager)

# 終了時に削除されていないタスクだけを保存
with open("data.json", mode='w', encoding="utf-8") as json_file:
    updated_data = []
    for task in task_manager.tasks:
        if not task.deleted:
            updated_data.append({
                "time": task.time,
                "title": task.title,
                "content": task.content
            })
    json.dump(updated_data, json_file, indent=4, ensure_ascii=False)
