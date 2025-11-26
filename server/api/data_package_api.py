from flask import request, Blueprint
from server.data_package_server import (get_data_packages, get_data_package_detail, buy_data_package,
                                             download_data_package, get_user_purchased_packages, create_data_package)

data_package_api = Blueprint('data_package_api', __name__)


@data_package_api.route('/test')
def test():
    return "数据包API测试"


@data_package_api.route('/list', methods=['GET', 'POST'])
def get_list():
    """
    获取数据包列表
    """
    data = request.json
    result = get_data_packages(data)
    return result


@data_package_api.route('/detail', methods=['GET', 'POST'])
def get_detail():
    """
    获取数据包详情
    """
    data = request.json
    result = get_data_package_detail(data)
    return result


@data_package_api.route('/buy', methods=['POST'])
def buy():
    """
    购买数据包
    """
    data = request.json
    result = buy_data_package(data)
    return result


@data_package_api.route('/download', methods=['GET', 'POST'])
def download():
    """
    下载数据包
    """
    data = request.json
    result = download_data_package(data)
    return result


@data_package_api.route('/purchased', methods=['GET', 'POST'])
def get_purchased():
    """
    获取用户已购买的数据包
    """
    data = request.json
    result = get_user_purchased_packages(data)
    return result


@data_package_api.route('/create', methods=['POST'])
def create():
    """
    添加数据包
    """
    data = request.json
    result = create_data_package(data)
    return result
