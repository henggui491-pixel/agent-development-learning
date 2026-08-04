"""
JSON 数据存储模块。

负责：
1. 从 books.json 读取图书
2. 把 Book 对象保存到 books.json
"""

import json
from pathlib import Path

from ..models.book import Book

DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "books.json"
)

def save_books(books, file_path=DATA_FILE):
    """将 Book 对象列表保存到 JSON 文件。"""
    path = Path(file_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    data = []

    for book in books:
        if not isinstance(book, Book):
            raise TypeError(
                "保存列表中的元素必须全部是 Book 对象。"
            )

        data.append(book.to_dict())

    with open(path, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=2
        )

def load_books(file_path=DATA_FILE):
    """从 JSON 文件加载 Book 对象列表。"""
    path = Path(file_path)

    if not path.exists():
        save_books([], path)
        return []

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(
                "图书数据最外层必须是列表。"
            )

        books = []

        for item in data:
            books.append(Book.from_dict(item))

        return books

    except json.JSONDecodeError as error:
        raise ValueError(
            f"books.json 不是合法 JSON:{error}"
        ) from error

    except (
        KeyError,
        TypeError,
        ValueError
    ) as error:
        raise ValueError(
            f"图书数据格式错误：{error}"
        ) from error