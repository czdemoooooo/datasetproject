from dao.wallet_dao import (get_user_balance as dao_get_user_balance,
                                   update_user_balance as dao_update_user_balance,
                                   create_transaction as dao_create_transaction,
                                   get_user_transactions as dao_get_user_transactions,
                                   get_user_withdrawals as dao_get_user_withdrawals,
                                   create_withdrawal as dao_create_withdrawal,
                                   update_withdrawal_status as dao_update_withdrawal_status)
from dao.user_dao import get_user_info as dao_get_user_info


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


def get_user_balance(data):
    """
    获取用户余额
    :param data: 查询数据
    :return: 用户余额
    """
    user_id = data.get('user_id')
    
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    balance = dao_get_user_balance(user_id)
    return {
        "code": 20000,
        "err": 0,
        "message": "获取用户余额成功",
        "data": {
            "balance": balance
        }
    }


def recharge_balance(data):
    """
    充值余额
    :param data: 充值数据
    :return: 充值结果
    """
    user_id = data.get('user_id')
    amount = data.get('amount')
    
    if is_null(user_id, amount):
        return {"err": 1, "message": "充值信息不能为空！", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    if amount <= 0:
        return {"err": 3, "message": "充值金额必须大于0", "data": {}}
    
    # 更新用户余额
    dao_update_user_balance(user_id, amount)
    
    # 创建交易记录
    dao_create_transaction(user_id, "income", amount, "余额充值")
    
    return {"code": 20000, "message": "充值成功！", "data": {}}


def get_user_transactions(data):
    """
    获取用户交易记录
    :param data: 查询数据
    :return: 交易记录列表
    """
    user_id = data.get('user_id')
    page = data.get('page', 1)
    page_size = data.get('page_size', 10)
    
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    transaction_list = dao_get_user_transactions(user_id, page, page_size)
    
    # 转换为字典格式
    transactions = []
    for transaction in transaction_list:
        transactions.append({
            "record_id": transaction[0],
            "user_id": transaction[1],
            "title": transaction[2],
            "amount": transaction[3],
            "record_type": transaction[4],
            "created_at": transaction[5]
        })
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取交易记录成功",
        "data": {
            "total": len(transactions),  # 实际项目中应该查询总记录数
            "items": transactions
        }
    }


def create_withdrawal(data):
    """
    创建提现申请
    :param data: 提现数据
    :return: 提现结果
    """
    user_id = data.get('user_id')
    amount = data.get('amount')
    payment_method_id = data.get('payment_method_id')
    
    if is_null(user_id, amount, payment_method_id):
        return {"err": 1, "message": "提现信息不能为空！", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    if amount <= 0:
        return {"err": 3, "message": "提现金额必须大于0", "data": {}}
    
    # 检查用户余额是否足够
    balance = dao_get_user_balance(user_id)
    if balance < amount:
        return {"err": 4, "message": "余额不足，无法提现", "data": {}}
    
    # 创建提现记录
    dao_create_withdrawal(user_id, amount, payment_method_id)
    
    # 创建交易记录（提现申请）
    dao_create_transaction(user_id, "expense", -amount, "提现申请")
    
    return {"code": 20000, "message": "提现申请提交成功，请等待审核！", "data": {}}


def get_user_withdrawals(data):
    """
    获取用户提现记录
    :param data: 查询数据
    :return: 提现记录列表
    """
    user_id = data.get('user_id')
    page = data.get('page', 1)
    page_size = data.get('page_size', 10)
    status = data.get('status')
    
    if is_null(user_id):
        return {"err": 1, "message": "用户ID不能为空", "data": {}}
    
    # 检查用户是否存在
    if not dao_get_user_info(user_id):
        return {"err": 2, "message": "用户不存在", "data": {}}
    
    withdrawal_list = dao_get_user_withdrawals(user_id, page, page_size, status)
    
    # 转换为字典格式
    withdrawals = []
    for withdrawal in withdrawal_list:
        withdrawals.append({
            "application_id": withdrawal[0],
            "user_id": withdrawal[1],
            "amount": withdrawal[2],
            "payment_method_id": withdrawal[3],
            "status": withdrawal[4],
            "created_at": withdrawal[5],
            "processed_at": withdrawal[6]
        })
    
    return {
        "code": 20000,
        "err": 0,
        "message": "获取提现记录成功",
        "data": {
            "total": len(withdrawals),  # 实际项目中应该查询总记录数
            "items": withdrawals
        }
    }
