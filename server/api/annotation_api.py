from flask import request, Blueprint
from server.annotation_server import (create_annotation_task, get_annotation_tasks_by_user,
                                               get_annotation_task_detail, submit_annotation, update_annotation_status)

annotation_api = Blueprint('annotation_api', __name__)


@annotation_api.route('/test')
def test():
    return "标注任务API测试"


@annotation_api.route('/create', methods=['POST'])
def create():
    """
    创建标注任务
    """
    data = request.json
    result = create_annotation_task(data)
    return result


@annotation_api.route('/list', methods=['GET', 'POST'])
def get_list():
    """
    获取用户的标注任务列表
    """
    data = request.json
    result = get_annotation_tasks_by_user(data)
    return result


@annotation_api.route('/detail', methods=['GET', 'POST'])
def get_detail():
    """
    获取标注任务详情
    """
    data = request.json
    result = get_annotation_task_detail(data)
    return result


@annotation_api.route('/submit', methods=['POST'])
def submit():
    """
    提交标注结果
    """
    data = request.json
    result = submit_annotation(data)
    return result


@annotation_api.route('/update_status', methods=['POST'])
def update_status():
    """
    更新标注任务状态
    """
    data = request.json
    result = update_annotation_status(data)
    return result
