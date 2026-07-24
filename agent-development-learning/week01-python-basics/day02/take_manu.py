"""
简单任务管理菜单。

当前版本只完成菜单循环和选项判断。
任务数据存储功能将在学习列表后继续实现。
"""


def show_menu() -> None:
    """显示任务管理菜单。"""
    print("\n====== 任务管理系统 ======")
    print("1. 添加任务")
    print("2. 查看任务")
    print("3. 删除任务")
    print("0. 退出系统")
    print("==========================")


def main() -> None:
    """持续显示菜单，直到用户选择退出。"""
    while True:
        show_menu()
        choice = input("请选择操作：").strip()

        if choice == "1":
            print("你选择了添加任务。")
            print("添加任务功能暂未实现。")

        elif choice == "2":
            print("你选择了查看任务。")
            print("查看任务功能暂未实现。")

        elif choice == "3":
            print("你选择了删除任务。")
            print("删除任务功能暂未实现。")

        elif choice == "0":
            print("已退出任务管理系统。")
            break

        else:
            print("无效选项，请输入 0、1、2 或 3。")

if __name__ == "__main__":
    main()