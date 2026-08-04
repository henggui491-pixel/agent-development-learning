"""
图书数据模型。

Book 负责：
1. 保存单本图书信息
2. 管理自身借阅状态
3. 转换为字典
4. 从字典恢复对象
"""


class Book:
    """表示图书馆中的一本图书。"""

    def __init__(
        self,
        book_id,
        title,
        author,
        is_borrowed=False
    ):
        """初始化图书对象。"""
        if type(book_id) is not int:
            raise TypeError("图书编号必须是整数。")

        if book_id <= 0:
            raise ValueError("图书编号必须大于 0。")

        if not isinstance(title, str):
            raise TypeError("书名必须是字符串。")

        if not isinstance(author, str):
            raise TypeError("作者必须是字符串。")

        if not isinstance(is_borrowed, bool):
            raise TypeError("借阅状态必须是布尔值。")

        title = title.strip()
        author = author.strip()

        if title == "":
            raise ValueError("书名不能为空。")

        if author == "":
            raise ValueError("作者不能为空。")

        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

    def borrow(self):
        """
        借阅图书。

        成功返回 True；
        已经借出时返回 False。
        """
        if self.is_borrowed:
            return False

        self.is_borrowed = True
        return True

    def return_book(self):
        """
        归还图书。

        成功返回 True；
        没有借出时返回 False。
        """
        if not self.is_borrowed:
            return False

        self.is_borrowed = False
        return True

    def to_dict(self):
        """将 Book 对象转换为可保存到 JSON 的字典。"""
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_borrowed": self.is_borrowed
        }

    @classmethod
    def from_dict(cls, data):
        """根据字典创建 Book 对象。"""
        if not isinstance(data, dict):
            raise TypeError("图书数据必须是字典。")

        return cls(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            is_borrowed=data.get("is_borrowed", False)
        )

    def __str__(self):
        """返回适合显示的图书信息。"""
        status = "已借出" if self.is_borrowed else "可借阅"

        return (
            f"编号：{self.book_id}，"
            f"书名：《{self.title}》，"
            f"作者：{self.author}，"
            f"状态：{status}"
        )