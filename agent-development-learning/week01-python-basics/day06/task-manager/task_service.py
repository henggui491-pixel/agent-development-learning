"""
任务业务逻辑模块。

负责：
1. 创建任务
2. 查找任务
3. 修改任务状态
4. 删除任务
5. 按状态筛选任务
"""

VALID_STATUSES = ["未完成", "进行中", "已完成"]


def get_next_task_id(tasks):
    """
    计算下一条任务的编号。

    编号规则：
    当前最大编号加 1。
    """
    max_id = 0
    for task in tasks:
        if task["id"] > max_id:
            max_id = task["id"]

    return max_id + 1

def find_task_by_id(tasks, task_id):
    """
    根据任务编号查找任务。

    找到时返回任务字典；
    找不到时返回 None。
    """
    for task in tasks:
        if task["id"] == task_id:
            return task

    return None

def create_task(tasks, title):
    """
    创建一条新任务并添加到任务列表。

    返回新创建的任务字典。
    """
    title = title.strip()

    if title == "":
        raise ValueError("任务名称不能为空。")
    
    task = {
        "id":get_next_task_id(tasks),
        "title":title,
        "status":"未完成"
    }

    tasks.append(task)
    
    return task

def change_task_status(tasks, task_id, new_status):
    """
    修改指定任务的状态。

    找到任务时返回修改后的任务；
    找不到任务时返回 None。
    """
    if new_status not in VALID_STATUSES:
        raise ValueError("任务状态无效。")

    task = find_task_by_id(tasks,task_id)
    if task is None:
        return None

    task["status"] = new_status
    return task

def remove_task(tasks, task_id):
    """
    根据任务编号删除任务。

    删除成功时返回被删除的任务；
    找不到任务时返回 None。
    """
    task = find_task_by_id(tasks,task_id)

    if task is None:
        return  None

    tasks.remove(task)

    return task

def filter_tasks_by_status(tasks, status):
    """
    根据任务状态筛选任务。

    返回满足条件的任务列表。
    """
    if status not in VALID_STATUSES:
        raise ValueError("任务状态无效。")

    filtered_tasks = []

    for task in tasks:
        if task["status"] == status:
            filtered_tasks.append(task)

    return filtered_tasks