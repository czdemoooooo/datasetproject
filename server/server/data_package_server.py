from dao.data_package_dao import (get_data_packages as dao_get_data_packages,
                                      get_data_package_detail as dao_get_data_package_detail,
                                      update_download_count as dao_update_download_count,
                                      create_data_package as dao_create_data_package,
                                      buy_data_package as dao_buy_data_package,
                                      get_user_purchased_packages as dao_get_user_purchased_packages)
from dao.user_dao import get_user_info as dao_get_user_info
from dao.wallet_dao import update_user_balance, create_transaction, get_user_balance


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


def get_data_packages(data):
    """
    获取数据包列表
    :param data: 查询数据
    :return: 数据包列表
    """
    page = data.get('page', 1)
    page_size = data.get('page_size', 10)
    category = data.get('category')
    
    package_list = dao_get_data_packages(page, page_size, category)
    
    # 转换为字典格式
    packages = []
    for package in package_list:
        packages.append({
            "package_id": package[0],
            "package_name": package[1],
            "description": package[2],
            "price": package[3],
            "category": package[4],
            "size": package[5],
            "download_count": package[6],
            "file_path": package[7],
            "created_by": package[8],
            "created_at": package[9],
            "updated_at": package[10]
        })
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取数据包列表成功",
        "data": {
            "total": len(packages),  # 实际项目中应该查询总记录数
            "items": packages
        }
    }


def get_data_package_detail(data):
    """
    获取数据包详情
    :param data: 查询数据
    :return: 数据包详情
    """
    package_id = data.get('package_id')
    
    if is_null(package_id):
        return {"err": 1, "message": "数据包ID不能为空", "data": {}}
    
    package_result = dao_get_data_package_detail(package_id)
    if not package_result:
        return {"err": 2, "message": "数据包不存在", "data": {}}
    
    package_info = package_result[0]
    return {
        "code": 20000,
        "err": 0,
        "message": "获取数据包详情成功",
        "data": {
            "package_id": package_info[0],
            "package_name": package_info[1],
            "description": package_info[2],
            "price": package_info[3],
            "category": package_info[4],
            "size": package_info[5],
            "download_count": package_info[6],
            "file_path": package_info[7],
            "created_by": package_info[8],
            "created_at": package_info[9],
            "updated_at": package_info[10]
        }
    }


def buy_data_package(data):
    """
    购买数据包
    :param data: 购买数据
    :return: 购买结果
    """
    package_id = data.get('package_id')
    user_id = data.get('user_id')
    
    if is_null(package_id, user_id):
        return {"err": 1, "message": "购买信息不能为空！", "data": {}}
    
    # 检查数据包是否存在
    package_result = dao_get_data_package_detail(package_id)
    if not package_result:
        return {"err": 2, "message": "数据包不存在", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 3, "message": "用户不存在", "data": {}}
    
    package_info = package_result[0]
    price = float(package_info[3])
    
    # 检查用户余额是否足够
    balance = get_user_balance(user_id)
    if balance < price:
        return {"err": 4, "message": "余额不足，请先充值", "data": {}}
    
    # 更新用户余额
    update_user_balance(user_id, -price)
    
    # 记录购买记录
    dao_buy_data_package(package_id, user_id, price)
    
    # 创建交易记录
    create_transaction(user_id, "expense", -price, f"购买数据包：{package_info[1]}")
    
    return {"code": 20000, "message": "购买成功！", "data": {"file_path": package_info[7]}}


def download_data_package(data):
    """
    下载数据包
    :param data: 下载数据
    :return: 下载结果
    """
    package_id = data.get('package_id')
    user_id = data.get('user_id')
    
    if is_null(package_id, user_id):
        return {"err": 1, "message": "下载信息不能为空！", "data": {}}
    
    # 检查数据包是否存在
    package_result = dao_get_data_package_detail(package_id)
    if not package_result:
        return {"err": 2, "message": "数据包不存在", "data": {}}
    
    package_info = package_result[0]
    
    # 更新下载次数
    dao_update_download_count(package_id)
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取下载链接成功",
        "data": {
            "file_path": package_info[7]
        }
    }


def get_user_purchased_packages(data):
    """
    获取用户已购买的数据包
    :param data: 查询数据
    :return: 数据包列表
    """
    user_id = data.get('user_id')
    page = data.get('page', 1)
    page_size = data.get('page_size', 10)
    
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    package_list = dao_get_user_purchased_packages(user_id, page, page_size)
    
    # 转换为字典格式
    packages = []
    for package in package_list:
        packages.append({
            "package_id": package[0],
            "package_name": package[1],
            "description": package[2],
            "price": package[3],
            "category": package[4],
            "size": package[5],
            "download_count": package[6],
            "file_path": package[7],
            "created_by": package[8],
            "created_at": package[9],
            "updated_at": package[10]
        })
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取已购买数据包列表成功",
        "data": {
            "total": len(packages),  # 实际项目中应该查询总记录数
            "items": packages
        }
    }


def create_data_package(data):
    """
    添加数据包
    :param data: 数据包信息
    :return: 添加结果
    """
    package_name = data.get('package_name')
    description = data.get('description')
    category = data.get('category')
    size = data.get('size')
    price = data.get('price')
    file_path = data.get('file_path')
    created_by = data.get('created_by')
    
    if is_null(package_name, description, category, size, price, file_path, created_by):
        return {"err": 1, "message": "数据包信息不能为空！", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(created_by):
        return {"err": 2, "message": "创建者不存在", "data": {}}
    
    # 执行创建操作
    result = dao_create_data_package(package_name, description, category, size, price, file_path, created_by)
    
    return {"code": 20000, "err": 0, "message": "数据包添加成功！", "data": {"result": result}}
