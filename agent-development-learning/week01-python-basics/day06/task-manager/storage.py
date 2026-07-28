"""
任务数据存储模块。

负责：
1. 从 tasks.json 读取任务
2. 将任务保存到 tasks.json
3. 处理文件不存在、JSON 损坏和文件读写错误
"""

import json
from pathlib import Path

# tasks.json 固定放在当前 storage.py 所在目录
TAKES_FILE = Path(__file__).with_name("take_json")

def save_tasks(tasks):
    """
    将任务列表保存到 JSON 文件。

    参数：
        tasks:任务列表。

    返回：
        保存成功返回 True:
        保存失败返回 False。
    """
    try:
        with open(TAKES_FILE,"w",encoding="utf-8") as file:
            json.dump(
                tasks,
                file,
                ensure_ascii = False,
                indent = 2
            )
        return True

    except OSError as error:
        print(f"文件保存失败:{error}")
        return False

def load_tasks():
    """
    从 JSON 文件中读取任务。

    返回：
        读取成功时返回任务列表；
        文件不存在或内容错误时返回空列表。
    """
    try:
        with open(TAKES_FILE,"r",encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            print("任务文件格式错误：最外层数据必须是列表。")
            return []

        for task in tasks:
            if not isinstance(task, dict):
                print("任务文件格式错误：每条任务必须是字典。")
                return []

            if (
                "id" not in task
                or "title" not in task
                or "status" not in task
            ):
                print("任务文件格式错误：任务缺少必要字段。")
                return []

        return tasks

    except FileNotFoundError:
        print("未找到 tasks.json，正在创建新的任务文件。")
        save_tasks([])
        return []

    except json.JSONDecodeError:
        print("tasks.json 内容损坏，将使用空任务列表。")
        return []

    except OSError as error:
        print(f"任务文件读取失败：{error}")
        return []

