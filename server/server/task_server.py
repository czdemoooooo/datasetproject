from dao.task_dao import (create_task as dao_create_task, get_task_list as dao_get_task_list,
                                  get_task_detail as dao_get_task_detail, update_task_status as dao_update_task_status,
                                  get_user_tasks as dao_get_user_tasks)
from dao.user_dao import get_user_info as dao_get_user_info


def is_null(*args):
    """
    检查参数是否为空
    :param args: 要检查的参数
    :return: 是否为空
    """
    for arg in args:
        if arg == '' or arg is None:
            return True
    return False


def create_task(data):
    """
    创建任务
    :param data: 任务数据
    :return: 创建结果
    """
    task_type = data.get('task_type')
    task_name = data.get('task_name') or data.get('title')  # 兼容旧版参数名
    task_description = data.get('description')
    data_quality = data.get('data_quality') or data.get('data_requirements')  # 兼容旧版参数名
    delivery_date = data.get('delivery_date')
    data_quantity = data.get('data_quantity', 0)
    created_by = data.get('created_by') or data.get('creator_id') or data.get('user_id')  # 兼容多种用户ID参数名
    
    if is_null(task_type, task_name, task_description, data_quality, delivery_date, created_by):
        return {"err": 1, "message": "任务信息不能为空！", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(created_by):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    dao_create_task(task_type, task_name, task_description, data_quality, delivery_date, created_by)
    return {"code": 20000, "message": "任务创建成功！", "data": {}}


def get_task_list(data):
    """
    获取任务列表
    :param data: 查询数据
    :return: 任务列表
    """
    page = data.get('page', 1)
    page_size = data.get('page_size', 10)
    task_type = data.get('task_type')
    status = data.get('status')
    
    task_list = dao_get_task_list(page, page_size, task_type, status)
    
    # 转换为字典格式
    tasks = []
    for task in task_list:
        tasks.append({
            "id": task[0],
            "task_type": task[1],
            "title": task[2],
            "description": task[3],
            "data_requirements": task[4],
            "delivery_date": task[5],
            "reward": task[6],
            "creator_id": task[7],
            "status": task[8],
            "participant_count": task[9],
            "create_time": task[10],
            "update_time": task[11]
        })
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取任务列表成功",
        "data": {
            "total": len(task_list),  # 实际项目中应该查询总记录数
            "items": tasks
        }
    }


def get_task_detail(data):
    """
    获取任务详情
    :param data: 查询数据
    :return: 任务详情
    """
    task_id = data.get('task_id')
    
    if is_null(task_id):
        return {"err": 1, "message": "任务ID不能为空", "data": {}}
    
    task_result = dao_get_task_detail(task_id)
    if not task_result:
        return {"err": 2, "message": "任务不存在", "data": {}}
    
    task_info = task_result[0]
    return {
        "code": 20000,
        "err": 0,
        "message": "获取任务详情成功",
        "data": {
            "id": task_info[0],
            "task_type": task_info[1],
            "title": task_info[2],
            "description": task_info[3],
            "data_requirements": task_info[4],
            "delivery_date": task_info[5],
            "reward": task_info[6],
            "creator_id": task_info[7],
            "status": task_info[8],
            "participant_count": task_info[9],
            "create_time": task_info[10],
            "update_time": task_info[11]
        }
    }


def update_task_status(data):
    """
    更新任务状态
    :param data: 更新数据
    :return: 更新结果
    """
    task_id = data.get('task_id')
    status = data.get('status')
    is_active = data.get('is_active')
    
    if is_null(task_id):
        return {"err": 1, "message": "任务ID不能为空", "data": {}}
    
    # 如果同时提供了status和is_active，优先使用is_active
    if is_active is not None:
        # 确保is_active是整数类型
        try:
            is_active = int(is_active)
        except ValueError:
            return {"err": 2, "message": "is_active必须是整数类型", "data": {}}
    elif status is not None:
        # 状态映射：将字符串状态转换为is_active整数值
        status_map = {
            'active': 1,
            'completed': 0,  # 任务完成后设为不活跃
            'pending': 1,    # 待处理任务设为活跃
            'processing': 1, # 处理中任务设为活跃
            'inactive': 0
        }
        is_active = status_map.get(status.lower(), 1)  # 默认设为活跃
    else:
        return {"err": 3, "message": "状态信息不能为空", "data": {}}
    
    # 检查任务是否存在
    if not dao_get_task_detail(task_id):
        return {"err": 4, "message": "任务不存在", "data": {}}
    
    dao_update_task_status(task_id, is_active)
    return {"code": 20000, "err": 0, "message": "任务状态更新成功", "data": {}}


def get_user_tasks(data):
    """
    获取用户相关的任务
    :param data: 查询数据
    :return: 任务列表
    """
    user_id = data.get('user_id')
    role = data.get('role', 'participant')
    page = data.get('page', 1)
    page_size = data.get('page_size', 10)
    
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    task_list = dao_get_user_tasks(user_id, role, page, page_size)
    
    # 转换为字典格式
    tasks = []
    for task in task_list:
        tasks.append({
            "id": task[0],
            "task_type": task[1],
            "title": task[2],
            "description": task[3],
            "data_requirements": task[4],
            "delivery_date": task[5],
            "reward": task[6],
            "creator_id": task[7],
            "status": task[8],
            "participant_count": task[9],
            "create_time": task[10],
            "update_time": task[11]
        })
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取用户任务列表成功",
        "data": {
            "total": len(task_list),  # 实际项目中应该查询总记录数
            "items": tasks
        }
    }
