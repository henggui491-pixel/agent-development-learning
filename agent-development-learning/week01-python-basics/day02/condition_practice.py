"""
第 2 天：条件判断练习

练习内容：
1. 判断正数、负数或零
2. 判断是否成年
3. 模拟用户名和密码登录
4. 根据任务状态输出提示
"""

def check_login() -> None:
    """使用固定账号和密码模拟登录。"""
    true_usename = "admin"
    true_password = "123"

    usename = input("请输入用户名").strip()
    password = input("请输入密码").strip()

    if usename == true_usename and password == true_password :
        print("登录成果")
    elif usename != true_usename :
        print("账号错误")
    else : 
        print("密码错误")

def main() -> None:
     print("\n===== 练习 3：登录判断 =====")
     check_login()

if __name__ == "__main__":
    main()

