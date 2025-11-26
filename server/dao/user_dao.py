from tools.mysqlconntool import mysqlconn


def user_login(username, password):
    """
    用户登录
    :param username: 用户名
    :param password: 密码
    :return: 用户信息
    """
    sql = 'SELECT * FROM users WHERE username = %s AND password_hash = %s'
    val = (username, password)
    result = mysqlconn.sql_select(sql, val)
    return result


def user_register(username, password):
    """
    用户注册
    :param username: 用户名
    :param password: 密码
    :return: 注册结果
    """
    sql = "INSERT INTO users (username, password_hash, balance, created_at, updated_at) VALUES (%s, %s, 0, NOW(), NOW())"
    val = (username, password)
    return mysqlconn.sql_update(sql, val)


def user_isexist(username):
    """
    检查用户是否存在
    :param username: 用户名
    :return: 是否存在
    """
    sql = "SELECT * FROM users WHERE username = %s"
    val = (username,)
    result = mysqlconn.sql_select(sql, val)
    return len(result) > 0


def get_user_info(user_id):
    """
    获取用户信息
    :param user_id: 用户ID
    :return: 用户信息
    """
    sql = "SELECT * FROM users WHERE user_id = %s"
    val = (user_id,)
    result = mysqlconn.sql_select(sql, val)
    return result


def update_user_info(user_id, avatar=None):
    """
    更新用户信息
    :param user_id: 用户ID
    :param avatar: 头像
    :return: 更新结果
    """
    update_fields = []
    update_values = []
    
    if avatar is not None:
        update_fields.append("avatar = %s")
        update_values.append(avatar)
    
    if not update_fields:
        return True
    
    update_fields.append("updated_at = NOW()")
    update_values.append(user_id)
    
    sql = f"UPDATE users SET {', '.join(update_fields)} WHERE user_id = %s"
    
    return mysqlconn.sql_update(sql, tuple(update_values))
