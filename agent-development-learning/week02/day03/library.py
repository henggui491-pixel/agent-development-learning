"""
图书馆管理类。

Library 负责：
1. 保存多个 Book 对象
2. 添加和删除图书
3. 查找和搜索图书
4. 协调图书的借阅与归还
"""

from book import Book

class Library:
    """表示一个图书馆。"""

    def __init__(self, name):
        """初始化图书馆。"""
        if not isinstance(name, str):
            raise TypeError("图书馆名称必须是字符串。")

        name = name.strip()

        if name == "":
            raise ValueError("图书馆名称不能为空。")

        self.name = name
        self.books = []

    def list_books(self):
        """显示图书馆中的全部图书。"""
        if not self.books:
            print(f"“{self.name}”当前没有图书。")
            return

        print(f"\n====== {self.name}馆藏列表 ======")
        print(f"当前共有 {len(self.books)} 本图书。")
        print("--------------------------------")

        for book in self.books:
            print(book)

        print("--------------------------------")

    def find_book_by_id(self, book_id):
        """
        根据编号查找图书。

        找到时返回 Book 对象；
        找不到时返回 None。
        """
        for book in self.books:
            if book.book_id == book_id:
                return book

        return None

    def add_book(self, book):
        """
        向图书馆添加图书。

        添加成功返回 True;
        编号重复时返回 False。
        """
        if not isinstance(book, Book):
            raise TypeError("只能向图书馆添加 Book 对象。")
        existing_book = self.find_book_by_id(book.book_id)

        if existing_book is not None:
            print(f"编号 {book.book_id} 已存在，不能重复添加。")
            return False

        self.books.append(book)
        print(f"《{book.title}》已加入“{self.name}”。")
        return True

    def delete_book(self, book_id):
        """
        根据编号删除图书。

        删除成功返回 True;
        图书不存在或仍在借出时返回 False。
        """
        book = self.find_book_by_id(book_id)

        if book is None:
            print(f"没有找到编号为 {book_id} 的图书。")
            return False
        
        if book.is_borrowed:
            print(f"《{book.title}》当前已借出，不能从馆藏中删除。")
            return False
        
        self.books.remove(book)
        print(f"《{book.title}》已从馆藏中删除。")
        return True

    def search_books_by_title(self, keyword):
        """
        根据书名关键词搜索图书。

        返回匹配的 Book 对象列表。
        """
        if not isinstance(keyword, str):
            raise TypeError("搜索关键词必须是字符串。")

        keyword = keyword.strip().lower()
        if keyword == "":
            return []

        results = []
        for book in self.books:
            if keyword in book.title.lower():
                results.append(book)

        return results

    def borrow_book(self, book_id):
        """
        根据图书编号借阅图书。

        图书不存在时返回 False;
        图书存在时由 Book.borrow() 决定结果。
        """
        book = self.find_book_by_id(book_id)

        if book is None:
            print(f"没有找到编号为 {book_id} 的图书。")
            return False

        return book.borrow()

    def return_book(self, book_id):
        """
        根据图书编号归还图书。

        图书不存在时返回 False;
        图书存在时由 Book.return_book() 决定结果。
        """
        book = self.find_book_by_id(book_id)

        if book is None:
            print(f"没有找到编号为 {book_id} 的图书。")
            return False

        return book.return_book()

    def __str__(self):
        """返回图书馆的概要信息。"""
        return f"图书馆：{self.name}，馆藏数量：{len(self.books)}"