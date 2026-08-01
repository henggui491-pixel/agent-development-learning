"""
Book 类手工测试。

当前阶段暂不使用 unittest 或 pytest,
通过顺序执行不同场景验证类的行为。
"""

from book import Book

def print_test_title(title):
    """输出测试标题。"""
    print(f"\n===== {title} =====")

def test_normal_creation():
    """测试正常创建图书。"""
    print_test_title("测试 1:正常创建图书")

    book = Book(1, "Python编程:从入门到实践", "埃里克·马瑟斯")

    print(book)

    assert book.book_id == 1
    assert book.title == "Python编程:从入门到实践"
    assert book.author == "埃里克·马瑟斯"
    assert book.is_borrowed is False

    print("测试通过：图书属性初始化正确。")

def test_borrow_and_return():
    """测试借阅和归还状态变化。"""
    print_test_title("测试 2:借阅和归还")

    book = Book(2, "Java核心技术", "凯·霍斯特曼")

    borrow_result = book.borrow()

    assert borrow_result is True
    assert book.is_borrowed is True
    print(book)

    return_result = book.return_book()

    assert return_result is True
    assert book.is_borrowed is False
    print(book)

    print("测试通过：借阅和归还状态变化正确。")

def test_duplicate_borrow():
    """测试重复借阅。"""
    print_test_title("测试 3:重复借阅")

    book = Book(3, "数据结构", "严蔚敏")

    first_result = book.borrow()
    second_result = book.borrow()

    assert first_result is True
    assert second_result is False
    assert book.is_borrowed is True

    print("测试通过：程序阻止了重复借阅。")


def test_duplicate_return():
    """测试未借出时归还。"""
    print_test_title("测试 4:重复归还")

    book = Book(4, "计算机网络", "谢希仁")

    result = book.return_book()

    assert result is False
    assert book.is_borrowed is False

    print("测试通过：程序阻止了无效归还。")

def test_invalid_book_id_type():
    """测试图书编号类型错误。"""
    print_test_title("测试 5:图书编号类型错误")

    try:
        Book("1", "Python编程", "张三")
    except TypeError as error:
        print(f"捕获到预期异常：{error}")
    else:
        raise AssertionError("测试失败：字符串编号应该触发 TypeError。")

def test_invalid_book_id_value():
    """测试图书编号取值错误。"""
    print_test_title("测试 6:图书编号取值错误")

    try:
        Book(0, "Python编程", "张三")
    except ValueError as error:
        print(f"捕获到预期异常：{error}")
    else:
        raise AssertionError("测试失败：编号 0 应该触发 ValueError。")


def test_empty_title():
    """测试空书名。"""
    print_test_title("测试 7:空书名")

    try:
        Book(1, "   ", "张三")
    except ValueError as error:
        print(f"捕获到预期异常：{error}")
    else:
        raise AssertionError("测试失败：空书名应该触发 ValueError。")


def test_empty_author():
    """测试空作者。"""
    print_test_title("测试 8:空作者")

    try:
        Book(1, "Python编程", "   ")
    except ValueError as error:
        print(f"捕获到预期异常：{error}")
    else:
        raise AssertionError("测试失败：空作者应该触发 ValueError。")

def main():
    """运行全部手工测试。"""
    test_normal_creation()
    test_borrow_and_return()
    test_duplicate_borrow()
    test_duplicate_return()
    test_invalid_book_id_type()
    test_invalid_book_id_value()
    test_empty_title()
    test_empty_author()

    print("\n全部手工测试通过。")


if __name__ == "__main__":
    main()