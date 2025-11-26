from tools.mysqlconntool import mysqlconn


def create_annotation_task(task_id, user_id, audio_url, language='chinese'):
    """
    创建标注任务
    :param task_id: 任务ID
    :param user_id: 用户ID
    :param audio_url: 音频文件URL
    :param language: 语言类型，默认为中文
    :return: 创建结果
    """
    # 确保language值在数据库ENUM范围内
    if language not in ['chinese', 'english']:
        language = 'chinese'
    
    sql = """
    INSERT INTO annotation_tasks (task_id, user_id, audio_url, is_completed, 
                                 language, created_at, updated_at)
    VALUES (%s, %s, %s, 0, %s, NOW(), NOW())
    """
    val = (task_id, user_id, audio_url, language)
    return mysqlconn.sql_update(sql, val)


def get_annotation_tasks_by_user(user_id, page=1, page_size=10, is_completed=None):
    """
    获取用户的标注任务
    :param user_id: 用户ID
    :param page: 页码
    :param page_size: 每页大小
    :param is_completed: 是否完成
    :return: 标注任务列表
    """
    where_clause = ["user_id = %s"]
    params = [user_id]
    
    if is_completed is not None:
        where_clause.append("is_completed = %s")
        params.append(is_completed)
    
    where_str = "WHERE " + " AND ".join(where_clause)
    offset = (page - 1) * page_size
    
    sql = f"""
    SELECT * FROM annotation_tasks 
    {where_str} 
    ORDER BY created_at DESC 
    LIMIT %s OFFSET %s
    """
    params.extend([page_size, offset])
    
    return mysqlconn.sql_select(sql, tuple(params))


def get_annotation_task_detail(annotation_id):
    """
    获取标注任务详情
    :param annotation_id: 标注任务ID
    :return: 标注任务详情
    """
    sql = "SELECT * FROM annotation_tasks WHERE annotation_id = %s"
    val = (annotation_id,)
    return mysqlconn.sql_select(sql, val)


def submit_annotation(annotation_id, transcript):
    """
    提交标注结果
    :param annotation_id: 标注任务ID
    :param transcript: 标注内容
    :return: 更新结果
    """
    sql = """
    UPDATE annotation_tasks 
    SET transcript = %s, is_completed = 1, updated_at = NOW() 
    WHERE annotation_id = %s
    """
    val = (transcript, annotation_id)
    return mysqlconn.sql_update(sql, val)


def update_annotation_status(annotation_id, is_completed):
    """
    更新标注任务状态
    :param annotation_id: 标注任务ID
    :param is_completed: 是否完成
    :return: 更新结果
    """
    sql = "UPDATE annotation_tasks SET is_completed = %s, updated_at = NOW() WHERE annotation_id = %s"
    val = (is_completed, annotation_id)
    return mysqlconn.sql_update(sql, val)
