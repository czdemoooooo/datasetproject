from tools.mysqlconntool import mysqlconn


def get_data_packages(page=1, page_size=10, category=None):
    """
    获取数据包列表
    :param page: 页码
    :param page_size: 每页大小
    :param category: 分类
    :return: 数据包列表
    """
    where_clause = []
    params = []
    
    if category:
        where_clause.append("category = %s")
        params.append(category)
    
    where_str = "WHERE " + " AND ".join(where_clause) if where_clause else ""
    offset = (page - 1) * page_size
    
    sql = f"""
    SELECT * FROM data_packages 
    {where_str} 
    ORDER BY created_at DESC 
    LIMIT %s OFFSET %s
    """
    params.extend([page_size, offset])
    
    return mysqlconn.sql_select(sql, tuple(params))


def get_data_package_detail(package_id):
    """
    获取数据包详情
    :param package_id: 数据包ID
    :return: 数据包详情
    """
    sql = "SELECT * FROM data_packages WHERE package_id = %s"
    val = (package_id,)
    return mysqlconn.sql_select(sql, val)


def update_download_count(package_id):
    """
    更新下载次数
    :param package_id: 数据包ID
    :return: 更新结果
    """
    sql = "UPDATE data_packages SET download_count = download_count + 1 WHERE package_id = %s"
    val = (package_id,)
    return mysqlconn.sql_update(sql, val)


def create_data_package(package_name, description, category, size, price, file_path, created_by):
    """
    创建数据包
    :param package_name: 数据包名称
    :param description: 描述
    :param category: 分类
    :param size: 大小
    :param price: 价格
    :param file_path: 文件路径
    :param created_by: 创建者ID
    :return: 创建结果
    """
    sql = """
    INSERT INTO data_packages (package_name, description, category, size, price, file_path, 
                              created_by, download_count, created_at, updated_at)
    VALUES (%s, %s, %s, %s, %s, %s, %s, 0, NOW(), NOW())
    """
    val = (package_name, description, category, size, price, file_path, created_by)
    return mysqlconn.sql_update(sql, val)


def buy_data_package(package_id, user_id, order_amount):
    """
    购买数据包
    :param package_id: 数据包ID
    :param user_id: 用户ID
    :param order_amount: 订单金额
    :return: 购买结果
    """
    # 记录购买记录
    sql = """
    INSERT INTO orders (package_id, user_id, order_amount, order_status, created_at, paid_at)
    VALUES (%s, %s, %s, 'paid', NOW(), NOW())
    """
    val = (package_id, user_id, order_amount)
    return mysqlconn.sql_update(sql, val)


def get_user_purchased_packages(user_id, page=1, page_size=10):
    """
    获取用户已购买的数据包
    :param user_id: 用户ID
    :param page: 页码
    :param page_size: 每页大小
    :return: 数据包列表
    """
    offset = (page - 1) * page_size
    
    sql = """
    SELECT dp.* FROM data_packages dp
    JOIN orders o ON dp.package_id = o.package_id
    WHERE o.user_id = %s AND o.order_status = 'paid'
    ORDER BY o.paid_at DESC
    LIMIT %s OFFSET %s
    """
    val = (user_id, page_size, offset)
    return mysqlconn.sql_select(sql, val)
