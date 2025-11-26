from dao.user_dao import (user_login as dao_user_login,
                                  user_register as dao_user_register,
                                  user_isexist as dao_user_isexist,
                                  get_user_info as dao_get_user_info,
                                  update_user_info as dao_update_user_info)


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


def user_isexist(username):
    """
    检查用户是否存在
    :param username: 用户名
    :return: 是否存在
    """
    return dao_user_isexist(username)


def user_login(data):
    """
    用户登录
    :param data: 登录数据
    :return: 登录结果
    """
    username = data.get('username', '')
    password = data.get('password', '')
    
    if is_null(username, password):
        return {"err": 1, "message": "账号或密码不能为空！", "data": {}}
    
    user_result = dao_user_login(username, password)
    if user_result:
        user_info = user_result[0]
        result = {
            "code": 20000,
            "err": 0,
            "message": "登录成功",
            "data": {
                "token": f"user_{user_info[0]}",
                "userid": user_info[0],
                "username": user_info[1],
                "avatar": user_info[3],
                "balance": user_info[4]
            }
        }
    elif user_isexist(username):
        result = {"err": 2, "message": "密码错误，请输入正确密码", "data": {}}
    else:
        result = {"err": 3, "message": "不存在该用户，请先注册!", "data": {}}
    
    return result


def user_register(data):
    """
    用户注册
    :param data: 注册数据
    :return: 注册结果
    """
    username = data.get('username', '')
    password = data.get('password', '')
    
    if is_null(username, password):
        return {"err": 1, "message": "账号或密码不能为空！", "data": {}}
    
    if user_isexist(username):
        return {"err": 2, "message": "用户已存在，请直接登录", "data": {}}
    
    dao_user_register(username, password)
    return {"code": 20000, "message": "注册成功！", "data": {}}


def get_user_info(user_id):
    """
    获取用户信息
    :param user_id: 用户ID
    :return: 用户信息
    """
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    user_result = dao_get_user_info(user_id)
    if not user_result:
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    user_info = user_result[0]
    return {
        "code": 20000,
        "err": 0,
        "message": "获取用户信息成功",
        "data": {
            "id": user_info[0],
            "username": user_info[1],
            "avatar": user_info[3],
            "balance": user_info[4],
            "created_at": user_info[5],
            "updated_at": user_info[6]
        }
    }


def update_user_info(data):
    """
    更新用户信息
    :param data: 更新数据
    :return: 更新结果
    """
    user_id = data.get('user_id')
    avatar = data.get('avatar')
    
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    result = dao_update_user_info(user_id, avatar)
    if result:
        return {"code": 20000, "err": 0, "message": "更新用户信息成功", "data": {}}
    else:
        return {"err": 3, "message": "更新用户信息失败", "data": {}}
