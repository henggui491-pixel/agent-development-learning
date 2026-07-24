"""
第 2 天：循环练习

练习内容：
1. 输出 1 到 100
2. 计算 1 到 100 的和
3. 密码输入验证
4. 演示 break 和 continue
"""

def print_numbers() -> None:
    """输出 1 到 100。"""
    print("1 到 100:")

    for number in range(1,101):
        print(number,end="")

    print()

def calculate_sum() -> None:
    """计算 1 到 100 的和。"""
    total = 0
    for number in range(1,101):
        total += number

    print(f"1 到 100 的和是:{total}")

def demonstrate_break_continue() -> None:
    """演示 continue 和 break。"""
    print("输出 1 到 10,但跳过 5,并在遇到 9 时结束：")

    for number in range(1,11):
        if number == 5:
            continue
        elif number == 9:
            break
        else:
            print(number)

def main() -> None:
    """依次运行循环练习。"""
    print("===== 练习 1：输出 1 到 100 =====")
    print_numbers()

    print("\n===== 练习 2：计算 1 到 100 的和 =====")
    calculate_sum()

    print("\n===== 练习 4：break 和 continue =====")
    demonstrate_break_continue()


if __name__ == "__main__":
    main()
