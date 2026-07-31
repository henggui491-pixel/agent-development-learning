"""
第二周第 1 天：图书类练习

学习内容：
1. 定义类
2. 使用 __init__ 初始化对象
3. 使用 self 保存对象属性
4. 创建和调用对象方法
"""
class Book:
    """表示图书馆中的一本书。"""
    def __init__(self, book_id, title, author):
        """初始化图书对象。"""
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def show_info(self):
        """显示当前图书的信息。"""
        status = "已借出" if self.is_borrowed else "可借阅"

        print(
            f"编号：{self.book_id},"
            f"书名：{self.title},"
            f"作者：{self.author},"
            f"状态：{status}"
        )

    def borrow(self):
        """借阅当前图书。"""
        if self.is_borrowed:
            print(f"《{self.title}》已经被借出，不能重复借阅。")
            return False

        self.is_borrowed = True
        print(f"《{self.title}》借阅成功。")
        return True

    def return_book(self):
        """归还当前图书。"""
        if not self.is_borrowed:
            print(f"《{self.title}》当前没有被借出，无需归还。")
            return False

        self.is_borrowed = False
        print(f"《{self.title}》归还成功。")
        return True

def main():
    """创建图书对象并测试相关方法。"""
    book1 = Book(1, "Python编程:从入门到实践", "埃里克·马瑟斯")
    book2 = Book(2, "Java核心技术", "凯·霍斯特曼")

    print("===== 初始图书信息 =====")
    book1.show_info()
    book2.show_info()

    print("\n===== 借阅第一本书 =====")
    book1.borrow()
    book1.show_info()

    print("\n===== 尝试重复借阅 =====")
    book1.borrow()

    print("\n===== 归还第一本书 =====")
    book1.return_book()
    book1.show_info()


if __name__ == "__main__":
    main()