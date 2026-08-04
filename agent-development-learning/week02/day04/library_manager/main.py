"""
图书管理系统程序入口。

main.py 负责：
1. 显示菜单
2. 读取用户输入
3. 调用业务层
4. 调用存储层
"""

from .models.book import Book
from .services.library import Library
from .storage.json_storage import load_books, save_books


def show_menu():
    """显示主菜单。"""
    print("\n====== 图书管理系统 ======")
    print("1. 添加图书")
    print("2. 查看全部图书")
    print("3. 搜索图书")
    print("4. 删除图书")
    print("5. 借阅图书")
    print("6. 归还图书")
    print("0. 保存并退出")
    print("===========================")


def read_positive_int(prompt):
    """
    读取大于 0 的整数。

    输入正确时返回整数；
    输入错误时返回 None。
    """
    raw_value = input(prompt).strip()

    try:
        value = int(raw_value)

        if value <= 0:
            print("请输入大于 0 的整数。")
            return None

        return value

    except ValueError:
        print("输入内容必须是整数。")
        return None


def display_books(books):
    """统一显示图书列表。"""
    if not books:
        print("没有符合条件的图书。")
        return

    print(f"\n共有 {len(books)} 本图书：")
    print("--------------------------------")

    for book in books:
        print(book)

    print("--------------------------------")


def persist_library(library):
    """保存当前馆藏。"""
    try:
        save_books(library.list_books())
        return True

    except OSError as error:
        print(f"图书数据保存失败：{error}")
        return False

    except (TypeError, ValueError) as error:
        print(f"图书数据无法保存：{error}")
        return False


def handle_add_book(library):
    """处理添加图书。"""
    book_id = read_positive_int("请输入图书编号：")

    if book_id is None:
        return

    title = input("请输入书名：").strip()
    author = input("请输入作者：").strip()

    try:
        book = Book(
            book_id=book_id,
            title=title,
            author=author
        )

        added = library.add_book(book)

    except (TypeError, ValueError) as error:
        print(f"添加失败：{error}")
        return

    if not added:
        print(f"编号 {book_id} 已存在，不能重复添加。")
        return

    if persist_library(library):
        print("图书添加成功，并已保存。")
        print(book)
    else:
        print("图书已加入当前程序，但保存失败。")


def handle_list_books(library):
    """处理查看全部图书。"""
    books = library.list_books()

    if not books:
        print("当前没有图书。")
        return

    display_books(books)


def handle_search_books(library):
    """处理图书搜索。"""
    keyword = input("请输入书名关键词：").strip()

    if keyword == "":
        print("搜索关键词不能为空。")
        return

    try:
        results = library.search_books_by_title(keyword)

    except (TypeError, ValueError) as error:
        print(f"搜索失败：{error}")
        return

    if not results:
        print(f"没有找到包含“{keyword}”的图书。")
        return

    display_books(results)


def handle_delete_book(library):
    """处理删除图书。"""
    book_id = read_positive_int("请输入要删除的图书编号：")

    if book_id is None:
        return

    book = library.find_book_by_id(book_id)

    if book is None:
        print(f"没有找到编号为 {book_id} 的图书。")
        return

    print("即将删除：")
    print(book)

    confirmation = input(
        "确认删除吗？输入 y 确认："
    ).strip().lower()

    if confirmation != "y":
        print("已取消删除。")
        return

    try:
        deleted_book = library.delete_book(book_id)

    except ValueError as error:
        print(f"删除失败：{error}")
        return

    if deleted_book is None:
        print("图书不存在，删除失败。")
        return

    if persist_library(library):
        print(f"《{deleted_book.title}》已删除并保存。")
    else:
        print("图书已从当前程序删除，但保存失败。")


def handle_borrow_book(library):
    """处理图书借阅。"""
    book_id = read_positive_int("请输入要借阅的图书编号：")

    if book_id is None:
        return

    try:
        success = library.borrow_book(book_id)

    except LookupError as error:
        print(error)
        return

    book = library.find_book_by_id(book_id)

    if not success:
        print(f"《{book.title}》已经被借出。")
        return

    if persist_library(library):
        print(f"《{book.title}》借阅成功，并已保存。")
    else:
        print("借阅状态已修改，但保存失败。")


def handle_return_book(library):
    """处理图书归还。"""
    book_id = read_positive_int("请输入要归还的图书编号：")

    if book_id is None:
        return

    try:
        success = library.return_book(book_id)

    except LookupError as error:
        print(error)
        return

    book = library.find_book_by_id(book_id)

    if not success:
        print(f"《{book.title}》当前没有被借出。")
        return

    if persist_library(library):
        print(f"《{book.title}》归还成功，并已保存。")
    else:
        print("归还状态已修改，但保存失败。")


def main():
    """程序主入口。"""
    try:
        books = load_books()

    except (OSError, ValueError) as error:
        print(f"读取历史图书失败：{error}")
        print("系统将使用空馆藏启动。")
        books = []

    library = Library(
        name="Python 学习图书馆",
        books=books
    )

    print("图书管理系统启动成功。")
    print(f"已加载 {len(library.list_books())} 本历史图书。")

    while True:
        show_menu()
        choice = input("请选择操作：").strip()

        if choice == "1":
            handle_add_book(library)

        elif choice == "2":
            handle_list_books(library)

        elif choice == "3":
            handle_search_books(library)

        elif choice == "4":
            handle_delete_book(library)

        elif choice == "5":
            handle_borrow_book(library)

        elif choice == "6":
            handle_return_book(library)

        elif choice == "0":
            if persist_library(library):
                print("数据已保存，系统退出。")
            else:
                print("数据保存失败，系统退出。")

            break

        else:
            print("无效选项，请输入 0~6。")


if __name__ == "__main__":
    main()