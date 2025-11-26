from tools.mysqlconntool import mysqlconn


def create_task(task_type, task_name, task_description, data_quality, delivery_date, created_by):
    """
    创建任务
    :param task_type: 任务类型
    :param task_name: 任务名称
    :param task_description: 任务描述
    :param data_quality: 数据质量要求
    :param delivery_date: 交付日期
    :param created_by: 创建者ID
    :return: 创建结果
    """
    sql = """
    INSERT INTO tasks (task_type, task_name, task_description, data_quality, delivery_date, created_by, is_active, 
                      data_quantity, created_at, updated_at)
    VALUES (%s, %s, %s, %s, %s, %s, 1, 0, NOW(), NOW())
    """
    val = (task_type, task_name, task_description, data_quality, delivery_date, created_by)
    return mysqlconn.sql_update(sql, val)


def get_task_list(page=1, page_size=10, task_type=None, is_active=None):
    """
    获取任务列表
    :param page: 页码
    :param page_size: 每页大小
    :param task_type: 任务类型
    :param is_active: 任务是否活跃
    :return: 任务列表
    """
    where_clause = []
    params = []
    
    if task_type:
        where_clause.append("task_type = %s")
        params.append(task_type)
    if is_active is not None:
        where_clause.append("is_active = %s")
        params.append(is_active)
    
    where_str = "WHERE " + " AND ".join(where_clause) if where_clause else ""
    offset = (page - 1) * page_size
    
    sql = f"""
    SELECT * FROM tasks 
    {where_str} 
    ORDER BY created_at DESC 
    LIMIT %s OFFSET %s
    """
    params.extend([page_size, offset])
    
    return mysqlconn.sql_select(sql, tuple(params))


def get_task_detail(task_id):
    """
    获取任务详情
    :param task_id: 任务ID
    :return: 任务详情
    """
    sql = "SELECT * FROM tasks WHERE task_id = %s"
    val = (task_id,)
    return mysqlconn.sql_select(sql, val)


def update_task_status(task_id, is_active):
    """
    更新任务状态
    :param task_id: 任务ID
    :param is_active: 任务是否活跃（1-活跃, 0-不活跃）
    :return: 更新结果
    """
    sql = "UPDATE tasks SET is_active = %s, updated_at = NOW() WHERE task_id = %s"
    val = (is_active, task_id)
    return mysqlconn.sql_update(sql, val)


def get_user_tasks(user_id, role='participant', page=1, page_size=10):
    """
    获取用户相关的任务
    :param user_id: 用户ID
    :param role: 角色（creator/participant）
    :param page: 页码
    :param page_size: 每页大小
    :return: 任务列表
    """
    if role == 'creator':
        where_clause = "WHERE created_by = %s"
        params = [user_id]
    else:
        where_clause = "WHERE task_id IN (SELECT task_id FROM task_participants WHERE user_id = %s)"
        params = [user_id]
    
    offset = (page - 1) * page_size
    
    sql = f"""
    SELECT * FROM tasks 
    {where_clause} 
    ORDER BY created_at DESC 
    LIMIT %s OFFSET %s
    """
    params.extend([page_size, offset])
    
    return mysqlconn.sql_select(sql, tuple(params))
