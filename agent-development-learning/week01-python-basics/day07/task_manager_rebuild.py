"""
第一周独立重写项目：命令行任务管理系统

功能：
1. 添加任务
2. 查看任务
3. 修改任务状态
4. 使用 JSON 保存任务
5. 处理错误输入和文件异常
"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks_rebuild.json")

STATUS_OPTIONS = {
    "1": "未完成",
    "2": "进行中",
    "3": "已完成"
}

def save_tasks(tasks):
    """
    将任务列表保存到 JSON 文件。

    保存成功返回 True,失败返回 False。
    """
    try:
        with open(DATA_FILE,"w",encoding="utf-8") as file:
            json.dump(
                tasks,
                file,
                ensure_ascii=False,
                indent=2
            )
        return True
    except OSError as error:
        print("任务保存失败")
        return False

def load_tasks():
    """
    从 JSON 文件读取任务。

    文件不存在或内容错误时返回空列表。
    """
    try:
        with open(DATA_FILE,"r",encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks,list):
            print("文件格式错误")
            return []

        return tasks

    except FileNotFoundError:
        print("未找到文件，正在创建新文件")
        save_tasks([])
        return []

    except json.JSONDecodeError:
        print("任务文件不是正确的 JSON,将使用空任务列表。")
        return []

    except OSError as error:
        print(f"任务读取失败：{error}")
        return []

def show_menu():
    """显示主菜单。"""
    print("\n====== 独立重写任务管理系统 ======")
    print("1. 添加任务")
    print("2. 查看所有任务")
    print("3. 修改任务状态")
    print("0. 保存并退出")
    print("==================================")

def get_next_task_id(tasks):
    max_id = 0

    for task in tasks:
        if task["id"] > max_id:
            max_id = task["id"]

    return max_id + 1

def find_task_by_id(tasks,task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return  None

def read_task_id():
    """
    读取并校验任务编号。

    输入正确时返回整数，输入错误时返回 None。
    """
    raw_task_id = input("请输入任务编号：").strip()

    try:
        task_id = int(raw_task_id)

        if task_id <= 0:
            print("任务编号必须是大于 0 的整数。")
            return None

        return task_id

    except ValueError:
        print("任务编号必须是整数。")
        return None

def add_task(tasks):
    title = input("请输入添加的task名称").strip()
    if title == "":
        print("名称不能为空，请重新输入")
        return

    task = {
        "id":get_next_task_id(tasks),
        "title":title,
        "status":"未完成"
    }
    tasks.append(task)
    if save_tasks(tasks):
        print("任务添加成功，并已保存")
        print(f"编号：{task['id']}")
        print(f"名称：{task['title']}")
        print(f"状态：{task['status']}")
    else:
        print("任务已添加到内存，但保存文件失败。")

def select_status():
    """
    读取用户选择的任务状态。

    选择正确时返回状态字符串，错误时返回 None。
    """
    print("1. 未完成")
    print("2. 进行中")
    print("3. 已完成")

    choice = input("请选择新的状态：").strip()

    if choice not in STATUS_OPTIONS:
        print("状态选项无效。")
        return None

    return STATUS_OPTIONS[choice]   

def list_tasks(tasks):
    if not tasks:
        print("当前任务列表没用任务")
        return

    print(f"\n当前共有{len(tasks)}条任务")
    print("--------------------------------")
    for task in tasks:
        print(f"任务id:{task["id"]}")
        print(f"任务名称:{task["title"]}")
        print(f"任务状态:{task["status"]}")
        print("--------------------------------")

def update_task_status(tasks):
    task_id = read_task_id()
    if task_id is None:
        return
    task = find_task_by_id(tasks,task_id)
    if task is None:
        print("当前任务列表没有这个任务")
        return
    print(f"任务名称：{task['title']}")
    print(f"当前状态：{task['status']}")

    old_status = task["status"]
    new_status = select_status()

    if new_status is None:
        return
    task["status"] = new_status
    if save_tasks(tasks):
        print("任务添加成功，并已保存")
        print(f"修改前的状态为{old_status}")
        print(f"修改后的状态为{new_status}")
    else:
        print("任务已添加到内存，但保存文件失败。")

def main():
    tasks = load_tasks()
    print("任务管理系统启动成功。")
    print(f"已加载 {len(tasks)} 条历史任务。")
    while True:
        show_menu()
        choice = input("请输入操作").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            update_task_status(tasks)
        elif choice == "0":
            if save_tasks(tasks):
                print("任务已保存，系统退出。")
            else:
                print("任务保存失败，系统退出。")
            break
        else:
            print("无效输入,请输入0,1,2,3其中的数字")

if __name__ == "__main__":
    main()

            

