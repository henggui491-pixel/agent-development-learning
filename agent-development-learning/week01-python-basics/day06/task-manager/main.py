"""
Python 命令行任务管理系统。

main.py 负责：
1. 显示菜单
2. 接收用户输入
3. 调用任务业务函数
4. 调用 JSON 存储函数
"""

from storage import load_tasks, save_tasks
from task_service import (
    change_task_status,
    create_task,
    filter_tasks_by_status,
    find_task_by_id,
    remove_task,
)

STATUS_OPTIONS = {
    "1": "未完成",
    "2": "进行中",
    "3": "已完成"
}


def show_menu():
    """显示主菜单。"""
    print("\n====== Python 任务管理系统 ======")
    print("1. 添加任务")
    print("2. 查看所有任务")
    print("3. 修改任务状态")
    print("4. 删除任务")
    print("5. 按状态筛选任务")
    print("0. 保存并退出")
    print("=================================")

def print_tasks(tasks):
    """以统一格式输出任务列表。"""
    if not tasks:
        print("没有符合条件的任务。")
        return

    print(f"\n共有 {len(tasks)} 条任务：")
    print("---------------------------------")

    for task in tasks:
        print(f"编号：{task['id']}")
        print(f"名称：{task['title']}")
        print(f"状态：{task['status']}")
        print("---------------------------------")

def read_task_id():
    """
    读取并校验任务编号。

    输入正确时返回整数；
    输入错误时返回 None。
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

def select_status():
    """
    显示状态选项并读取选择。

    选择有效时返回对应状态；
    选择无效时返回 None。
    """
    print("1. 未完成")
    print("2. 进行中")
    print("3. 已完成")

    choice = input("请选择状态：").strip()

    if choice not in STATUS_OPTIONS:
        print("状态选项无效。")
        return None

    return STATUS_OPTIONS[choice]

def handle_add_task(tasks):
    """处理添加任务操作。"""
    title = input("请输入任务名称：")

    try:
        task = create_task(tasks, title)
    except ValueError as error:
        print(error)
        return

    if save_tasks(tasks):
        print("任务添加成功，并已保存。")
        print(f"编号：{task['id']}")
        print(f"名称：{task['title']}")
        print(f"状态：{task['status']}")
    else:
        print("任务已添加到当前程序，但保存失败。")

def handle_list_tasks(tasks):
    """处理查看全部任务操作。"""
    if not tasks:
        print("当前没有任务。")
        return

    print_tasks(tasks)

def handle_update_task(tasks):
    """处理修改任务状态操作。"""
    if not tasks:
        print("当前没有任务，无法修改。")
        return

    task_id = read_task_id()

    if task_id is None:
        return

    task = find_task_by_id(tasks, task_id)

    if task is None:
        print(f"没有找到编号为 {task_id} 的任务。")
        return

    print(f"任务名称：{task['title']}")
    print(f"当前状态：{task['status']}")
    print("请选择新的任务状态：")

    new_status = select_status()

    if new_status is None:
        return

    old_status = task["status"]

    updated_task = change_task_status(
        tasks,
        task_id,
        new_status
    )

    if updated_task is None:
        print("任务状态修改失败。")
        return

    if save_tasks(tasks):
        print("任务状态修改成功，并已保存。")
        print(f"原状态：{old_status}")
        print(f"新状态：{updated_task['status']}")
    else:
        print("状态已修改，但保存到文件失败。")

def handle_delete_task(tasks):
    """处理删除任务操作。"""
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
    print(f"名称：{task['title']}")
    print(f"状态：{task['status']}")

    confirmation = input("确认删除吗？输入 y 确认：").strip().lower()

    if confirmation != "y":
        print("已取消删除。")
        return

    deleted_task = remove_task(tasks, task_id)

    if deleted_task is None:
        print("任务删除失败。")
        return

    if save_tasks(tasks):
        print(f"任务“{deleted_task['title']}”已删除并保存。")
    else:
        print("任务已从当前程序删除，但保存失败。")

def handle_filter_tasks(tasks):
    """处理按状态筛选任务操作。"""
    if not tasks:
        print("当前没有任务，无法筛选。")
        return

    print("请选择需要查看的任务状态：")
    status = select_status()

    if status is None:
        return

    try:
        filtered_tasks = filter_tasks_by_status(
            tasks,
            status
        )
    except ValueError as error:
        print(error)
        return

    if not filtered_tasks:
        print(f"当前没有状态为“{status}”的任务。")
        return

    print(f"\n状态为“{status}”的任务：")
    print_tasks(filtered_tasks)


def main():
    """程序主入口。"""
    tasks = load_tasks()

    print("任务管理系统启动成功。")
    print(f"已加载 {len(tasks)} 条历史任务。")

    while True:
        show_menu()
        choice = input("请选择操作：").strip()

        if choice == "1":
            handle_add_task(tasks)

        elif choice == "2":
            handle_list_tasks(tasks)

        elif choice == "3":
            handle_update_task(tasks)

        elif choice == "4":
            handle_delete_task(tasks)

        elif choice == "5":
            handle_filter_tasks(tasks)

        elif choice == "0":
            if save_tasks(tasks):
                print("任务已保存，系统退出。")
            else:
                print("任务保存失败，系统退出。")

            break

        else:
            print("无效选项，请输入 0、1、2、3、4 或 5。")


if __name__ == "__main__":
    main()