from flask import request, Blueprint
from server.task_server import create_task, get_task_list, get_task_detail, update_task_status, get_user_tasks

task_api = Blueprint('task_api', __name__)


@task_api.route('/test')
def test():
    return "任务API测试"


@task_api.route('/create', methods=['POST'])
def create():
    """
    创建任务
    """
    data = request.json
    result = create_task(data)
    return result


@task_api.route('/list', methods=['GET', 'POST'])
def get_list():
    """
    获取任务列表
    """
    data = request.json
    result = get_task_list(data)
    return result


@task_api.route('/detail', methods=['GET', 'POST'])
def get_detail():
    """
    获取任务详情
    """
    data = request.json
    result = get_task_detail(data)
    return result


@task_api.route('/update_status', methods=['POST'])
def update_status():
    """
    更新任务状态
    """
    data = request.json
    result = update_task_status(data)
    return result


@task_api.route('/user_tasks', methods=['GET', 'POST'])
def get_user_tasks_api():
    """
    获取用户相关的任务
    """
    data = request.json
    result = get_user_tasks(data)
    return result
