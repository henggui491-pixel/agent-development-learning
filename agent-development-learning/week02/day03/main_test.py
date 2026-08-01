"""
Book 与 Library 类的手工测试。

验证内容：
1. 创建图书馆
2. 添加图书
3. 阻止重复编号
4. 查看图书
5. 根据编号查找
6. 根据书名搜索
7. 借阅和归还
8. 删除图书
9. 处理不存在的图书
"""

from book import Book
from library import Library

def print_section(title):
    """显示测试分区标题。"""
    print(f"\n===== {title} =====")


def main():
    """运行 Book 和 Library 的全部测试。"""

    print_section("测试 1:创建图书馆")
    library = Library("西安邮电大学图书馆")

    print(library)

    assert library.name == "西安邮电大学图书馆"
    assert len(library.books) == 0

    print_section("测试 2:创建并添加图书")

    book1 = Book(
        1,
        "Python编程:从入门到实践",
        "埃里克·马瑟斯"
    )

    book2 = Book(
        2,
        "Java核心技术",
        "凯·霍斯特曼"
    )

    book3 = Book(
        3,
        "流畅的Python",
        "卢西亚诺·拉马略"
    )

    book4 = Book(
        4,
        "数据结构",
        "严蔚敏"
    )

    assert library.add_book(book1) is True
    assert library.add_book(book2) is True
    assert library.add_book(book3) is True
    assert library.add_book(book4) is True

    assert len(library.books) == 4

    print_section("测试 3:阻止重复编号")

    duplicate_book = Book(
        1,
        "重复编号测试",
        "测试作者"
    )

    assert library.add_book(duplicate_book) is False
    assert len(library.books) == 4

    print_section("测试 4:查看全部图书")

    library.list_books()

    print_section("测试 5:根据编号查找")

    found_book = library.find_book_by_id(2)

    assert found_book is book2
    assert found_book.title == "Java核心技术"

    print(f"找到图书：{found_book}")

    missing_book = library.find_book_by_id(99)

    assert missing_book is None

    print("编号 99 不存在，返回 None。")

    print_section("测试 6:根据书名搜索")

    search_results = library.search_books_by_title("python")

    assert len(search_results) == 2
    assert book1 in search_results
    assert book3 in search_results

    print("搜索关键词“python”的结果:")

    for book in search_results:
        print(book)

    print_section("测试 7:借阅图书")

    first_borrow_result = library.borrow_book(1)
    second_borrow_result = library.borrow_book(1)

    assert first_borrow_result is True
    assert second_borrow_result is False
    assert book1.is_borrowed is True

    print_section("测试 8:借出图书不能删除")

    delete_borrowed_result = library.delete_book(1)

    assert delete_borrowed_result is False
    assert library.find_book_by_id(1) is book1

    print_section("测试 9:归还图书")

    return_result = library.return_book(1)

    assert return_result is True
    assert book1.is_borrowed is False

    print_section("测试 10:归还后删除图书")

    delete_result = library.delete_book(1)

    assert delete_result is True
    assert library.find_book_by_id(1) is None
    assert len(library.books) == 3

    print_section("测试 11:操作不存在的图书")

    assert library.borrow_book(99) is False
    assert library.return_book(99) is False
    assert library.delete_book(99) is False

    print_section("测试 12:类型校验")

    try:
        library.add_book("这不是 Book 对象")
    except TypeError as error:
        print(f"捕获到预期异常：{error}")
    else:
        raise AssertionError(
            "测试失败：添加字符串时应该触发 TypeError。"
        )

    print_section("最终馆藏")

    library.list_books()

    print("\n全部测试通过。")


if __name__ == "__main__":
    main()