"""
图书类。

本文件用于练习：
1. 实例方法
2. 对象状态管理
3. 参数校验
4. raise 抛出异常
5. __str__ 字符串表示
"""

class Book:
    def __init__(self, book_id, title, author):
        """
        初始化图书对象。

        参数：
            book_id:图书编号，必须是大于 0 的整数；
            title:书名，必须是非空字符串；
            author:作者，必须是非空字符串。
        """
        if type(book_id) is not int:
            raise TypeError("图书编号必须是整数.")
        if book_id <= 0:
            raise ValueError("图书编号必须大于0.")
        if not isinstance(title, str):
            raise TypeError("书名必须是字符串.")
        if not isinstance(author, str):
            raise TypeError("作者名必须是字符串.")

        title = title.strip()
        author = author.strip()

        if title == "":
            raise ValueError("书名不能为空。")

        if author == "":
            raise ValueError("作者不能为空。")

        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        """
        借阅图书。

        返回：
            借阅成功返回 True;
            图书已经借出时返回 False。
        """
        if self.is_borrowed:
            print(f"《{self.title}》已经被借出，不能重复借阅。")
            return False
        self.is_borrowed = True
        print(f"《{self.title}》借阅成功")
        return True

    def return_book(self):
        """
        归还图书。

        返回：
            归还成功返回 True;
            图书没有借出时返回 False。
        """
        if not self.is_borrowed:
            print(f"《{self.title}》未被借出，无须归还。")
            return False
        self.is_borrowed = False
        print(f"《{self.title}》归还成功")
        return True

    def __str__(self):
        """返回适合向用户显示的图书信息。"""
        status = "已借阅"if self.is_borrowed else "未借阅"
        return(
            f"图书编号:{self.book_id},"
            f"书名：《{self.title}》，"
            f"作者：{self.author},"
            f"状态：{status}"
        )