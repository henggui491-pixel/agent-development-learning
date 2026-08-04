"""图书管理系统模块拆分后的手工测试。"""

from ..models.book import Book
from ..services.library import Library


def main():
    """运行基本业务测试。"""
    library = Library("测试图书馆")

    book1 = Book(1, "Python编程", "张三")
    book2 = Book(2, "Java编程", "李四")
    book3 = Book(3, "流畅的Python", "王五")

    assert library.add_book(book1) is True
    assert library.add_book(book2) is True
    assert library.add_book(book3) is True

    duplicate_book = Book(1, "重复编号", "测试作者")
    assert library.add_book(duplicate_book) is False

    assert len(library.list_books()) == 3

    found_book = library.find_book_by_id(2)

    assert found_book is book2
    assert found_book.title == "Java编程"
    assert library.find_book_by_id(99) is None

    search_results = library.search_books_by_title("python")

    assert len(search_results) == 2
    assert book1 in search_results
    assert book3 in search_results

    assert library.borrow_book(1) is True
    assert library.borrow_book(1) is False
    assert book1.is_borrowed is True

    try:
        library.delete_book(1)
    except ValueError:
        pass
    else:
        raise AssertionError(
            "借出的图书不应该允许删除。"
        )

    assert library.return_book(1) is True
    assert book1.is_borrowed is False

    deleted_book = library.delete_book(1)

    assert deleted_book is book1
    assert library.find_book_by_id(1) is None
    assert len(library.list_books()) == 2

    print("全部模块测试通过。")


if __name__ == "__main__":
    main()