"""
图书馆业务逻辑。

Library 负责：
1. 管理多个 Book 对象
2. 添加和删除图书
3. 查找和搜索图书
4. 协调借阅与归还
"""

from ..models.book import Book


class Library:
    """表示一个图书馆。"""

    def __init__(self, name, books=None):
        """初始化图书馆。"""
        if not isinstance(name, str):
            raise TypeError("图书馆名称必须是字符串。")

        name = name.strip()

        if name == "":
            raise ValueError("图书馆名称不能为空。")

        self.name = name
        self._books = []

        if books is not None:
            for book in books:
                if not isinstance(book, Book):
                    raise TypeError(
                        "初始馆藏必须全部是 Book 对象。"
                    )

                if self.find_book_by_id(book.book_id) is not None:
                    raise ValueError(
                        f"图书编号 {book.book_id} 重复。"
                    )

                self._books.append(book)

    def list_books(self):
        """返回全部图书的副本。"""
        return list(self._books)

    def add_book(self, book):
        """
        添加图书。

        添加成功返回 True；
        编号重复时返回 False。
        """
        if not isinstance(book, Book):
            raise TypeError("只能添加 Book 对象。")

        if self.find_book_by_id(book.book_id) is not None:
            return False

        self._books.append(book)
        return True

    def find_book_by_id(self, book_id):
        """根据编号查找图书。"""
        for book in self._books:
            if book.book_id == book_id:
                return book

        return None

    def search_books_by_title(self, keyword):
        """根据书名关键词搜索图书。"""
        if not isinstance(keyword, str):
            raise TypeError("搜索关键词必须是字符串。")

        keyword = keyword.strip().lower()

        if keyword == "":
            return []

        results = []

        for book in self._books:
            if keyword in book.title.lower():
                results.append(book)

        return results

    def delete_book(self, book_id):
        """
        根据编号删除图书。

        成功返回被删除的 Book 对象；
        不存在时返回 None；
        已借出时抛出 ValueError。
        """
        book = self.find_book_by_id(book_id)

        if book is None:
            return None

        if book.is_borrowed:
            raise ValueError("已借出的图书不能删除。")

        self._books.remove(book)
        return book

    def borrow_book(self, book_id):
        """
        根据编号借阅图书。

        图书不存在时抛出 LookupError；
        其他情况返回 Book.borrow() 的结果。
        """
        book = self.find_book_by_id(book_id)

        if book is None:
            raise LookupError(
                f"没有找到编号为 {book_id} 的图书。"
            )

        return book.borrow()

    def return_book(self, book_id):
        """
        根据编号归还图书。

        图书不存在时抛出 LookupError；
        其他情况返回 Book.return_book() 的结果。
        """
        book = self.find_book_by_id(book_id)

        if book is None:
            raise LookupError(
                f"没有找到编号为 {book_id} 的图书。"
            )

        return book.return_book()

    def __str__(self):
        """返回图书馆概要信息。"""
        return (
            f"图书馆：{self.name}，"
            f"馆藏数量：{len(self._books)}"
        )