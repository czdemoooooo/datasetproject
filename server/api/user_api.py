from flask import request, Blueprint
from server.user_server import user_login, user_register, get_user_info, update_user_info

user_api = Blueprint('user_api', __name__)


@user_api.route('/test')
def test():
    return "用户API测试"


@user_api.route('/login', methods=['GET', 'POST'])
def login():
    """
    用户登录
    """
    data = request.json
    result = user_login(data)
    return result


@user_api.route('/register', methods=['POST'])
def register():
    """
    用户注册
    """
    data = request.json
    result = user_register(data)
    return result


@user_api.route('/info', methods=['GET', 'POST'])
def get_user_info_api():
    """
    获取用户信息
    """
    data = request.json
    user_id = data.get('user_id')
    result = get_user_info(user_id)
    return result


@user_api.route('/update', methods=['POST'])
def update_user_info_api():
    """
    更新用户信息
    """
    data = request.json
    result = update_user_info(data)
    return result
