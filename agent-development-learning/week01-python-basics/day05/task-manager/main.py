"""
任务管理系统 V3

新增功能：
1. 使用 JSON 文件保存任务
2. 程序启动时自动读取历史任务
3. 添加、修改、删除后自动保存
4. 处理文件不存在和 JSON 内容损坏的问题
"""

import json
from pathlib import Path

# tasks.json 始终位于 main.py 所在目录
TASKS_FILE = Path(__file__).with_name("tasks.json")

def save_tasks(tasks):
    """
    将任务列表保存到 JSON 文件。

    参数：
        tasks:需要保存的任务列表。

    返回：
        保存成功返回 True;
        保存失败返回 False。
    """
    try:
        with open(TASKS_FILE, "w", encoding="utf-8")as file :
            json.dump(
                tasks,
                file,
                ensure_ascii=False,
                indent=2
            )
        return True

    except OSError as error:
        print(f"任务保存失败：{error}")
        return False

def load_tasks():
    """
    从 JSON 文件中读取任务。

    返回：
        读取成功时返回任务列表；
        文件不存在或内容损坏时返回空列表。
    """
    try:
        with open(TASKS_FILE,"r",encoding="utf-8")as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            print("任务文件的数据格式不正确，将使用空任务列表。")
            return []

        return tasks

    except FileNotFoundError:
        print("未找到 tasks.json,正在创建新的任务文件。")
        save_tasks()
        return []

    except json.JSONDecodeError:
        print("tasks.json 内容损坏，将使用空任务列表。")
        return []

    except OSError as error:
        print(f"任务文件读取失败：{error}")
        return []

def show_menu():
    """显示任务管理系统菜单。"""
    print("\n====== 任务管理系统 V3 ======")
    print("1. 添加任务")
    print("2. 查看所有任务")
    print("3. 修改任务状态")
    print("4. 删除任务")
    print("0. 保存并退出")
    print("==============================")

def read_task_id():
    """
    读取并检查任务编号。

    返回：
        输入正确时返回整数；
        输入错误时返回 None。
    """
    raw_task_id = input("请输入任务id:").strip()
    try:
        task_id = int(raw_task_id)

        if task_id <= 0:
            print("任务编号必须是大于 0 的整数。")
            return  None
        
        return task_id

    except ValueError:
        print("输入的ID必须是整数:")
        return None

def find_task_by_id(tasks, task_id):
    """
    根据编号查找任务。

    找到时返回任务字典；
    找不到时返回 None。
    """
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None

def get_next_task_id(tasks):
    """计算下一条任务应使用的编号。"""
    if not tasks:
        return 1
    max_id = 0

    for task in tasks:
        if task["id"] > max_id:
            max_id = task["id"]

    return max_id + 1

def add_task(tasks):
    """添加任务并保存到 JSON 文件。"""
    while True:
        name = input("请输入任务名称:").strip()
        if name == "":
            print("任务名称不能为空，请重新输入")
        else:
            break

    task = {
        "id": get_next_task_id(tasks),
        "name": name,
        "status": "未完成"
    }

    tasks.append(task)
    if save_tasks(tasks):
        print("任务添加成功，并已保存。")
        print(f"任务编号：{task['id']}")
        print(f"任务名称：{task['name']}")
        print(f"任务状态：{task['status']}")
    else:
        print("任务已添加到当前程序，但写入文件失败。")

def list_tasks(tasks):
    """显示所有任务。"""
    if not tasks:
        print("当前没有任务。")
        return

    print(f"\n当前共有 {len(tasks)} 条任务。")
    print("====== 当前任务列表 ======")

    for task in tasks:
        print(f"编号：{task['id']}")
        print(f"名称：{task['name']}")
        print(f"状态：{task['status']}")
        print("--------------------------")

def update_task_status(tasks):
    """根据任务编号修改任务状态并保存。"""
    if not tasks:
        print("当前没有任务，无法修改状态。")
        return

    task_id = read_task_id()

    if task_id is None:
        return
    
    task = find_task_by_id(tasks,task_id)

    if task is None:
        print(f"没有找到编号为 {task_id} 的任务。")
        return

    print(f"任务名称：{task['name']}")
    print(f"当前状态：{task['status']}")
    print("\n请选择新的任务状态:")
    print("1. 未完成")
    print("2. 进行中")
    print("3. 已完成")

    status_choice = input("请输入任务状态：").strip()
    old_status = task["status"]
    status_mapping = {
        "未完成",
        "进行中",
        "已完成"
    }

    if status_choice not in status_mapping:
        print("输入的状态无效,请重新输入")
        return

    new_status = status_choice
    task["status"] = new_status

    if save_tasks(tasks):
        print("任务状态修改成功，并已保存。")
        print(f"任务名称：{task['name']}")
        print(f"原状态：{old_status}")
        print(f"新状态：{new_status}")
    else:
        print("状态已在当前程序中修改，但写入文件失败。")

def delete_task(tasks):
    """根据任务编号删除任务并保存。"""
    if not tasks:
        print("当前没有任务，无法删除。")
        return

    task_id = read_task_id()

    if task_id is None:
        return

    task = find_task_by_id(tasks, task_id)

    if task is None:
        print(f"没有找到编号为 {task_id} 的任务。")
        return

    print("即将删除以下任务：")
    print(f"编号：{task['id']}")
    print(f"名称：{task['name']}")
    print(f"状态：{task['status']}")

    confirm = input("确认删除吗？输入 y 确认：").strip().lower()

    if confirm != "y":
        print("已取消删除。")
        return

    tasks.remove(task)

    if save_tasks(tasks):
        print(f"任务“{task['name']}”已删除，并已保存。")
    else:
        print("任务已从当前程序删除，但写入文件失败。")

def main():
    """任务管理系统主程序。"""
    tasks = load_tasks()

    print("任务管理系统启动成功。")
    print(f"已从文件加载 {len(tasks)} 条任务。")

    while True:
        show_menu()
        choice = input("请输入您想执行的操作:").strip()
        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            list_tasks(tasks)

        elif choice == "3":
            update_task_status(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "0":
            if save_tasks(tasks):
                print("任务已保存，系统退出。")
            else:
                print("任务保存失败，系统退出。")

            break

        else:
            print("无效选项，请输入 0、1、2、3 或 4。")


if __name__ == "__main__":
    main()
