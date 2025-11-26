from tools.mysqlconntool import mysqlconn


def get_user_balance(user_id):
    """
    获取用户余额
    :param user_id: 用户ID
    :return: 用户余额
    """
    sql = "SELECT balance FROM users WHERE user_id = %s"
    val = (user_id,)
    result = mysqlconn.sql_select(sql, val)
    return result[0][0] if result else 0


def update_user_balance(user_id, amount):
    """
    更新用户余额
    :param user_id: 用户ID
    :param amount: 变动金额（正数为增加，负数为减少）
    :return: 更新结果
    """
    sql = "UPDATE users SET balance = balance + %s WHERE user_id = %s"
    val = (amount, user_id)
    return mysqlconn.sql_update(sql, val)


def create_transaction(user_id, record_type, amount, title):
    """
    创建交易记录
    :param user_id: 用户ID
    :param record_type: 记录类型（income/expense）
    :param amount: 金额
    :param title: 记录标题
    :return: 创建结果
    """
    sql = """
    INSERT INTO financial_records (user_id, record_type, amount, title, created_at)
    VALUES (%s, %s, %s, %s, NOW())
    """
    val = (user_id, record_type, amount, title)
    return mysqlconn.sql_update(sql, val)


def get_user_transactions(user_id, page=1, page_size=10):
    """
    获取用户交易记录
    :param user_id: 用户ID
    :param page: 页码
    :param page_size: 每页大小
    :return: 交易记录列表
    """
    offset = (page - 1) * page_size
    
    sql = """
    SELECT * FROM financial_records 
    WHERE user_id = %s 
    ORDER BY created_at DESC 
    LIMIT %s OFFSET %s
    """
    val = (user_id, page_size, offset)
    return mysqlconn.sql_select(sql, val)


def get_user_withdrawals(user_id, page=1, page_size=10, status=None):
    """
    获取用户提现记录
    :param user_id: 用户ID
    :param page: 页码
    :param page_size: 每页大小
    :param status: 状态
    :return: 提现记录列表
    """
    where_clause = ["user_id = %s"]
    params = [user_id]
    
    if status:
        where_clause.append("status = %s")
        params.append(status)
    
    where_str = "WHERE " + " AND ".join(where_clause)
    offset = (page - 1) * page_size
    
    sql = f"""
    SELECT * FROM withdrawal_applications 
    {where_str} 
    ORDER BY created_at DESC 
    LIMIT %s OFFSET %s
    """
    params.extend([page_size, offset])
    
    return mysqlconn.sql_select(sql, tuple(params))


def create_withdrawal(user_id, amount, payment_method_id):
    """
    创建提现申请
    :param user_id: 用户ID
    :param amount: 提现金额
    :param payment_method_id: 支付方式ID
    :return: 创建结果
    """
    sql = """
    INSERT INTO withdrawal_applications (user_id, amount, payment_method_id, status, created_at)
    VALUES (%s, %s, %s, 'pending', NOW())
    """
    val = (user_id, amount, payment_method_id)
    return mysqlconn.sql_update(sql, val)


def update_withdrawal_status(withdrawal_id, status):
    """
    更新提现状态
    :param withdrawal_id: 提现ID
    :param status: 新状态
    :return: 更新结果
    """
    sql = "UPDATE withdrawal_applications SET status = %s, processed_at = NOW() WHERE application_id = %s"
    val = (status, withdrawal_id)
    return mysqlconn.sql_update(sql, val)
