"""
任务管理系统 V2

功能：
1. 添加任务
2. 查看所有任务
3. 修改任务状态
4. 删除任务
5. 处理任务编号输入错误

当前任务数据只保存在内存中，
程序关闭后数据会消失。
"""


def show_menu():
    """显示任务管理系统菜单。"""
    print("\n====== 任务管理系统 V2 ======")
    print("1. 添加任务")
    print("2. 查看所有任务")
    print("3. 修改任务状态")
    print("4. 删除任务")
    print("0. 退出系统")
    print("==============================")

def read_task_id():
    """
    读取用户输入的任务编号。

    返回：
        输入正确时返回整数任务编号；
        输入错误时返回 None。
    """
    raw_task_id = input("请输入用户编号：").strip()
    try:
        task_id = int(raw_task_id)
        return task_id
    except ValueError:
        print("请输入正确的任务编号")
        return None

def find_task_by_id(tasks, task_id):
    """
    根据任务编号查找任务。

    参数：
        tasks:任务列表；
        task_id:需要查找的任务编号。

    返回：
        找到时返回任务字典；
        找不到时返回 None。
    """
    for task in tasks:
        if task["id"] == task_id:
            return task
        
    return None

def add_task(tasks):
    """添加一条新任务。"""
    while True:
        name = input("请输入任务名称:").strip()
        if name == "":
            print("任务名称不能为空")
        else:
            break

    if not tasks:    #if len(tasks) == 0
        task_id = 1
    else:
        task_id = tasks[-1]["id"]+1

    task = {
        "id":task_id,
        "name":name,
        "status":"未完成"
    }
    task.append(task)
    print("任务添加成功")
    print(f"任务编号为{task['id']}")
    print(f"任务名称为{task['name']}")
    print(f"任务状态为{task['status']}")

def list_tasks(tasks):
    """显示当前所有任务。"""
    if not tasks:
        print("当前没有任务")
        return

    print(f"\n当前共有{len(tasks)}条任务")
    print("====== 当前任务列表 ======")

    for task in tasks:
        print(f"编号：{task['id']}")
        print(f"名称：{task['name']}")
        print(f"状态：{task['status']}")
        print("--------------------------")

def update_task_status(tasks):
    """根据任务编号修改任务状态。"""
    if not tasks:
        print("当前没有任务")
        return
    task_id = read_task_id()

    if task_id == None:
        return

    task = find_task_by_id(tasks,task_id)

    if task is None:
        print(f"没有找到编号为 {task_id} 的任务。")
        return

    print(f"任务名称：{task['title']}")
    print(f"当前状态：{task['status']}")

    print("\n请选择新的任务状态:")
    print("1. 未完成")
    print("2. 进行中")
    print("3. 已完成")

    status_choice = input("请选择状态：").strip()
    status_mapping = {
        "未完成",
        "进行时",
        "已完成"
    }
    if status_choice not in status_mapping:
        print("输入的状态无效,修改失败")
        return

    old_status = task["status"]
    new_status = status_mapping["status_choice"]
    task["status"] = new_status

    print("任务状态修改成功。")
    print(f"任务名称：{task['title']}")
    print(f"原状态：{old_status}")
    print(f"新状态：{new_status}")

def delete_task(tasks):
    """根据任务编号删除任务。"""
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

    tasks.remove(task)
    print(f"任务“{task['title']}”已删除。")

def main():
    """任务管理系统主程序。"""
    tasks = []
    while True:
        show_menu()
        choice = input("请输入你想要进行的操作").strip()
        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            list_tasks(tasks)

        elif choice == "3":
            update_task_status(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "0":
            print("已退出任务管理系统。")
            break

        else:
            print("无效选项，请输入 0、1、2、3 或 4。")

if __name__ == "main":
    main()
    