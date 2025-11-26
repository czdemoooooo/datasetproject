from dao.annotation_dao import (create_annotation_task as dao_create_annotation_task,
                                      get_annotation_tasks_by_user as dao_get_annotation_tasks_by_user,
                                      get_annotation_task_detail as dao_get_annotation_task_detail,
                                      submit_annotation as dao_submit_annotation,
                                      update_annotation_status as dao_update_annotation_status)
from dao.task_dao import get_task_detail as dao_get_task_detail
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


def create_annotation_task(data):
    """
    创建标注任务
    :param data: 标注任务数据
    :return: 创建结果
    """
    task_id = data.get('task_id')
    user_id = data.get('user_id')
    audio_url = data.get('audio_url') or data.get('data_content')  # 兼容旧版参数名
    language = data.get('language', 'zh-CN')
    
    if is_null(task_id, user_id, audio_url):
        return {"err": 1, "message": "标注任务信息不能为空！", "data": {}}
    
    # 检查任务是否存在
    if not dao_get_task_detail(task_id):
        return {"err": 2, "message": "任务不存在", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 3, "message": "用户不存在", "data": {}}
    
    dao_create_annotation_task(task_id, user_id, audio_url, language)
    return {"code": 20000, "message": "标注任务创建成功！", "data": {}}


def get_annotation_tasks_by_user(data):
    """
    获取用户的标注任务
    :param data: 查询数据
    :return: 标注任务列表
    """
    user_id = data.get('user_id')
    page = data.get('page', 1)
    page_size = data.get('page_size', 10)
    is_completed = data.get('is_completed') or data.get('status')  # 兼容旧版参数名
    
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    annotation_tasks = dao_get_annotation_tasks_by_user(user_id, page, page_size, is_completed)
    
    # 转换为字典格式
    tasks = []
    for task in annotation_tasks:
        tasks.append({
            "annotation_id": task[0],
            "task_id": task[1],
            "user_id": task[2],
            "audio_url": task[3],
            "transcript": task[4],
            "is_completed": task[5],
            "language": task[6],
            "created_at": task[7],
            "updated_at": task[8]
        })
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取标注任务列表成功",
        "data": {
            "total": len(tasks),  # 实际项目中应该查询总记录数
            "items": tasks
        }
    }


def get_annotation_task_detail(data):
    """
    获取标注任务详情
    :param data: 查询数据
    :return: 标注任务详情
    """
    annotation_id = data.get('annotation_id')
    
    if is_null(annotation_id):
        return {"err": 1, "message": "标注任务ID不能为空", "data": {}}
    
    annotation_result = dao_get_annotation_task_detail(annotation_id)
    if not annotation_result:
        return {"err": 2, "message": "标注任务不存在", "data": {}}
    
    annotation_info = annotation_result[0]
    return {
        "code": 20000,
        "err": 0,
        "message": "获取标注任务详情成功",
        "data": {
            "annotation_id": annotation_info[0],
            "task_id": annotation_info[1],
            "user_id": annotation_info[2],
            "audio_url": annotation_info[3],
            "transcript": annotation_info[4],
            "is_completed": annotation_info[5],
            "language": annotation_info[6],
            "created_at": annotation_info[7],
            "updated_at": annotation_info[8]
        }
    }


def submit_annotation(data):
    """
    提交标注结果
    :param data: 标注结果数据
    :return: 提交结果
    """
    annotation_id = data.get('annotation_id')
    transcript = data.get('transcript')
    
    if is_null(annotation_id, transcript):
        return {"err": 1, "message": "标注信息不能为空！", "data": {}}
    
    # 检查标注任务是否存在
    if not dao_get_annotation_task_detail(annotation_id):
        return {"err": 2, "message": "标注任务不存在", "data": {}}
    
    dao_submit_annotation(annotation_id, transcript)
    return {"code": 20000, "message": "标注结果提交成功！", "data": {}}


def update_annotation_status(data):
    """
    更新标注任务状态
    :param data: 更新数据
    :return: 更新结果
    """
    annotation_id = data.get('annotation_id')
    
    # 显式检查is_completed和status参数，避免布尔值false被or操作符错误处理
    if 'is_completed' in data:
        is_completed = data.get('is_completed')
    elif 'status' in data:
        is_completed = data.get('status')  # 兼容旧版参数名
    else:
        is_completed = None
    
    if is_null(annotation_id) or is_completed is None:
        return {"err": 1, "message": "标注任务ID和状态不能为空", "data": {}}
    
    # 检查标注任务是否存在
    if not dao_get_annotation_task_detail(annotation_id):
        return {"err": 2, "message": "标注任务不存在", "data": {}}
    
    dao_update_annotation_status(annotation_id, is_completed)
    return {"code": 20000, "err": 0, "message": "标注任务状态更新成功", "data": {}}
