"""
任务管理系统 V1

当前版本功能：
1. 添加任务
2. 查看所有任务
3. 退出系统

任务数据只保存在程序运行期间。
关闭程序后，任务数据会消失。
"""


def show_menu():
    """显示任务管理系统菜单。"""
    print("\n====== 任务管理系统 V1 ======")
    print("1. 添加任务")
    print("2. 查看所有任务")
    print("0. 退出系统")
    print("==============================")


def add_task(tasks):
    """接收用户输入，创建一条新任务并添加到列表。"""
    while True:
        name = input("请输入任务名称：").strip()

        if name == "":
            print("任务名称不能为空")
        else:
            break
    if len(tasks) == 0:
        task_id = 1
    else:
        task_id = tasks[-1]["id"] + 1

    task = {
        "id" : task_id,
        "name" : name,
        "status" : "未完成"
    }

    tasks.append(task)
    print("任务添加成功。")
    print(f"任务编号：{task_id}")
    print(f"任务名称：{name}")
    print("任务状态：未完成")





def view_tasks(tasks):
    """查看当前所有任务。"""
    if len(tasks) == 0:
        print("当前没有任何任务")
    else:
        print("当前任务列表如下")
        print(f"\n当前共有{len(tasks)}个任务")
        for task in tasks:
            print(f"任务ID:{task['id']}")
            print(f"任务名称:{task['name']}")
            print(f"任务状态:{task['status']}")
            print("--------------------")


    

def main():
    """任务管理系统主程序。"""
    tasks = []
    while True:
        show_menu()
        choice =  input("请输入指令").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "0":
            print("已退出任务管理系统。")
            break
        else:
            print("无效指令,请输入1,2,0")


if __name__ == "__main__":
    main()