from flask import request, Blueprint
from server.wallet_server import (get_user_balance, recharge_balance, get_user_transactions,
                                         create_withdrawal, get_user_withdrawals)

wallet_api = Blueprint('wallet_api', __name__)


@wallet_api.route('/test')
def test():
    return "钱包API测试"


@wallet_api.route('/balance', methods=['GET', 'POST'])
def get_balance():
    """
    获取用户余额
    """
    data = request.json
    result = get_user_balance(data)
    return result


@wallet_api.route('/recharge', methods=['POST'])
def recharge():
    """
    充值余额
    """
    data = request.json
    result = recharge_balance(data)
    return result


@wallet_api.route('/transactions', methods=['GET', 'POST'])
def get_transactions():
    """
    获取用户交易记录
    """
    data = request.json
    result = get_user_transactions(data)
    return result


@wallet_api.route('/withdraw', methods=['POST'])
def withdraw():
    """
    创建提现申请
    """
    data = request.json
    result = create_withdrawal(data)
    return result


@wallet_api.route('/withdrawals', methods=['GET', 'POST'])
def get_withdrawals():
    """
    获取用户提现记录
    """
    data = request.json
    result = get_user_withdrawals(data)
    return result
