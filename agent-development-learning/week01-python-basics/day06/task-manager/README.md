# Python 命令行任务管理系统

一个使用 Python 开发的命令行任务管理工具。项目支持任务的
添加、查看、修改、删除、状态筛选和 JSON 持久化保存。

## 项目简介

本项目是 Python 基础学习阶段的综合实践项目，综合使用了：

- 变量和基本数据类型
- 条件判断
- 循环
- 列表和字典
- 函数
- 异常处理
- 文件读写
- JSON 数据持久化
- Python 模块拆分
- Git 版本控制

## 功能说明

1. 添加任务
2. 查看所有任务
3. 修改任务状态
4. 删除任务
5. 按状态筛选任务
6. JSON 自动保存
7. 程序重启后恢复历史任务
8. 非法输入和文件异常处理

任务状态包括：

- 未完成
- 进行中
- 已完成

## 技术栈

- Python 3.12
- Python 标准库
- JSON
- Git
- GitHub

本项目不依赖第三方 Python 库。

## 项目结构

```text
task-manager/
├─ main.py
├─ task_service.py
├─ storage.py
├─ tasks.json
├─ README.md
├─ TESTING.md
└─ .gitignore
```

文件职责：

- `main.py`：菜单、输入输出和程序入口
- `task_service.py`：任务业务逻辑
- `storage.py`：JSON 文件读取和保存
- `tasks.json`：任务数据
- `TESTING.md`：系统测试记录

## 运行环境

- Python 3.12 或兼容版本
- Windows、Linux 或 macOS
- 终端、PowerShell 或命令提示符

## 安装与运行

克隆仓库：

```bash
git clone 你的仓库地址
```

进入项目目录：

```bash
cd agent-development-learning/week01-python-basics/day06/task-manager
```

运行程序：

```bash
python main.py
```

Windows 中也可以使用：

```powershell
py main.py
```

## 使用示例

程序启动后显示：

```text
====== Python 任务管理系统 ======
1. 添加任务
2. 查看所有任务
3. 修改任务状态
4. 删除任务
5. 按状态筛选任务
0. 保存并退出
=================================
```

添加任务：

```text
请选择操作：1
请输入任务名称：学习 Python
任务添加成功，并已保存。
```

筛选任务：

```text
请选择操作：5
1. 未完成
2. 进行中
3. 已完成
请选择状态：3
```

## 数据保存

任务数据保存在 `tasks.json` 中。

添加、修改和删除任务后，程序会立即保存最新数据，因此重新
启动程序后仍能恢复历史任务。

## 测试

系统测试内容记录在 `TESTING.md` 中，包括：

- 初次启动
- 无效菜单输入
- 空任务名称
- 错误任务编号
- 任务状态修改
- 任务删除
- 状态筛选
- JSON 持久化
- JSON 内容损坏

## 已知问题

- 当前仅支持命令行交互
- 任务数据只保存在本地 JSON 文件中
- 暂不支持截止时间和优先级
- 暂不支持多用户
- 暂不支持模糊搜索

## 后续计划

- 增加任务优先级
- 增加截止时间
- 增加关键词搜索
- 使用 MySQL 保存数据
- 使用 FastAPI 提供后端接口
- 开发 Web 前端界面