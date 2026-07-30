# Python 与 Agent 开发第一周总结

## 一、本周学习内容

本周完成了 Python 开发环境配置，并学习了以下内容：

1. Python 文件的创建和运行
2. `print()`、`input()` 和变量
3. 字符串、整数、浮点数和布尔值
4. 条件判断 `if`、`elif`、`else`
5. 循环 `for`、`while`
6. `break` 和 `continue`
7. 列表和字典
8. 函数、参数和返回值
9. 异常处理 `try`、`except`
10. 文件读写和 JSON 持久化
11. Python 模块拆分
12. Git 提交和 GitHub 仓库上传

## 二、已经掌握的内容

目前已经能够：

- 独立创建和运行 Python 文件
- 使用变量保存用户输入
- 使用条件判断处理不同情况
- 使用循环实现持续运行的菜单
- 使用列表保存多条任务
- 使用字典描述单条任务
- 将程序拆分成多个函数
- 使用 `try...except` 处理输入错误
- 使用 JSON 保存和读取任务
- 使用 Git 记录代码版本

## 三、仍然不够熟练的内容

目前仍需继续加强：

- 函数参数在多个模块之间的传递
- 局部变量和全局变量的区别
- `return` 和 `print()` 的区别
- 异常类型的选择
- Git 远程仓库和代理配置
- 独立设计较大程序的能力

## 四、本周遇到的主要问题

### 问题 1：安装 Python 3.12 后仍显示 Python 3.11

#### 报错或现象

执行：

```powershell
python --version
```

仍然显示 Python 3.11，并且 pip 路径指向 Anaconda。

#### 原因

系统中的 `python` 命令优先匹配到了 Anaconda 的 Python 3.11，而不是新安装的 Python 3.12。

#### 修改方法

使用：

```powershell
py -3.12 --version
```

确认 Python 3.12 已安装，并为项目创建 Python 3.12 虚拟环境。

#### 今后如何避免

每次进入项目后先检查：

```powershell
python --version
where.exe python
```

确保当前项目使用了正确的解释器。

---

### 问题 2：PowerShell 出现 `>>`

#### 报错或现象

输入 Git 命令后，PowerShell 显示：

```text
>>
```

并且后面的命令不能正常执行。

#### 原因

上一条命令中的引号、括号或其他语法没有正确结束，PowerShell 等待继续输入。

#### 修改方法

按：

```text
Ctrl + C
```

终止当前命令，然后重新逐条输入完整命令。

#### 今后如何避免

每次只执行一条命令，并检查双引号、单引号和括号是否配对。

---

### 问题 3：Git 推送出现 TLS 错误

#### 报错信息

```text
TLS connect error
unexpected eof while reading
```

#### 原因

Git 配置了本地代理：

```text
http://127.0.0.1:7897
```

代理服务、代理端口或网络连接不稳定，导致 TLS 连接提前断开。

#### 修改方法

检查：

```powershell
git config --global --get http.proxy
git config --global --get https.proxy
Test-NetConnection 127.0.0.1 -Port 7897
```

确认代理软件是否运行以及代理端口是否正确。

#### 今后如何避免

推送前先执行：

```powershell
git ls-remote origin
```

确认能正常连接远程仓库，再执行 `git push`。

---

### 问题 4：错误任务编号导致程序崩溃

#### 报错信息

用户输入字母后，`int()` 产生：

```text
ValueError
```

#### 原因

`int("abc")` 无法将普通字符串转换成整数。

#### 修改方法

使用：

```python
try:
    task_id = int(raw_task_id)
except ValueError:
    print("任务编号必须是整数")
```

#### 今后如何避免

凡是用户输入需要进行类型转换时，都要考虑输入非法内容的情况。

## 五、本周完成的项目

本周完成了一个 Python 命令行任务管理系统。

项目支持：

- 添加任务
- 查看任务
- 修改任务状态
- 删除任务
- 按状态筛选任务
- JSON 数据持久化
- 非法输入处理
- 文件不存在和 JSON 损坏处理

第七天还从空文件重新完成了一个简化版本，用于检验是否真正掌握了列表、字典、函数、异常处理和 JSON 文件操作。

## 六、下周改进计划

下周计划重点学习：

1. Python 面向对象基础
2. 类和对象
3. 模块与包
4. 虚拟环境和依赖管理
5. HTTP 和 REST API 基础
6. FastAPI 入门
7. 使用 API 构建一个简单 Agent 项目

## 七、第一周自我评价

本周已经完成 Python 基础知识和第一个命令行项目，但还需要减少直接复制代码，增加独立设计、独立排错和口头解释代码的训练。