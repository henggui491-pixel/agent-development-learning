"""
学生类练习。

属性：
1. 学号
2. 姓名
3. 年龄

方法：
1. 显示学生信息
2. 修改年龄
"""
class Student:
    def __init__(self,number,name,age):
        "初始化学生对象"
        self.number = number
        self.name = name
        self.age = age

    def show_info(self):
        """显示学生基本信息。"""
        print(
            f"学号：{self.number},"
            f"姓名：{self.name},"
            f"年龄：{self.age}"
        )

    def update_age(self,new_age):
        "修改学生年龄"
        if new_age <= 0:
            print("年龄必须是大于 0 的整数。")
            return False
        old_age = self.age
        self.age = new_age
        print(
            f"{self.name}的年龄已从"
            f"{old_age}岁修改为{self.age}岁。"
        )
        return True

def main():
    """创建学生对象并测试方法。"""
    student1 = Student("2026001", "张三", 23)
    student2 = Student("2026002", "李四", 24)

    print("===== 初始学生信息 =====")
    student1.show_info()
    student2.show_info()

    print("\n===== 修改年龄 =====")
    student1.update_age(24)
    student1.show_info()

    print("\n===== 测试错误年龄 =====")
    student2.update_age(-1)
    student2.show_info()


if __name__ == "__main__":
    main()