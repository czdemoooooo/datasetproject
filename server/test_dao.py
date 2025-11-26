#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试修复后的DAO文件
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dao.user_dao import *
from dao.task_dao import *
from dao.annotation_dao import *
from dao.data_package_dao import *
from dao.wallet_dao import *

def test_user_dao():
    """
    测试user_dao.py
    """
    print("\n=== 测试user_dao.py ===")
    try:
        # 测试用户注册
        user_id = register_user("testuser", "password123", "test@example.com")
        print(f"注册用户成功: {user_id}")
        
        # 测试用户登录
        user = login_user("testuser", "password123")
        print(f"用户登录成功: {user}")
        
        # 测试检查用户是否存在
        exists = check_user_exists("testuser")
        print(f"检查用户是否存在: {exists}")
        
        # 测试获取用户信息
        user_info = get_user_info(user['user_id'])
        print(f"获取用户信息: {user_info}")
        
        # 测试更新用户信息
        update_user_info(user['user_id'], nickname="Test User")
        print("更新用户信息成功")
        
        return True
    except Exception as e:
        print(f"测试user_dao.py失败: {e}")
        return False

def test_task_dao():
    """
    测试task_dao.py
    """
    print("\n=== 测试task_dao.py ===")
    try:
        # 测试创建任务
        task_data = {
            'task_type': 'audio',
            'task_name': '测试音频任务',
            'task_description': '这是一个测试音频任务',
            'data_quantity': 100,
            'data_quality': '高质量',
            'delivery_date': '2025-12-31',
            'creator_id': 1
        }
        task_id = create_task(**task_data)
        print(f"创建任务成功: {task_id}")
        
        # 测试获取任务列表
        tasks = get_task_list(page=1, page_size=10, task_type='audio')
        print(f"获取任务列表成功: {len(tasks)} 个任务")
        
        # 测试获取任务详情
        if tasks:
            task_detail = get_task_detail(tasks[0]['task_id'])
            print(f"获取任务详情成功: {task_detail}")
        
        return True
    except Exception as e:
        print(f"测试task_dao.py失败: {e}")
        return False

def test_annotation_dao():
    """
    测试annotation_dao.py
    """
    print("\n=== 测试annotation_dao.py ===")
    try:
        # 测试创建标注任务
        annotation_task_id = create_annotation_task(
            task_id=1,
            user_id=1,
            audio_url="http://example.com/audio.mp3",
            language="chinese"
        )
        print(f"创建标注任务成功: {annotation_task_id}")
        
        # 测试获取用户标注任务
        user_annotations = get_annotation_tasks_by_user(user_id=1, is_completed=0)
        print(f"获取用户标注任务成功: {len(user_annotations)} 个任务")
        
        return True
    except Exception as e:
        print(f"测试annotation_dao.py失败: {e}")
        return False

def test_data_package_dao():
    """
    测试data_package_dao.py
    """
    print("\n=== 测试data_package_dao.py ===")
    try:
        # 测试获取数据包列表
        packages = get_data_packages(page=1, page_size=10)
        print(f"获取数据包列表成功: {len(packages)} 个数据包")
        
        # 测试创建数据包
        package_id = create_data_package(
            package_name="测试数据包",
            description="这是一个测试数据包",
            category="audio",
            size="10MB",
            price=100.00,
            file_path="http://example.com/package.zip",
            created_by=1
        )
        print(f"创建数据包成功: {package_id}")
        
        return True
    except Exception as e:
        print(f"测试data_package_dao.py失败: {e}")
        return False

def test_wallet_dao():
    """
    测试wallet_dao.py
    """
    print("\n=== 测试wallet_dao.py ===")
    try:
        # 测试获取用户余额
        balance = get_user_balance(1)
        print(f"获取用户余额成功: {balance}")
        
        # 测试创建交易记录
        transaction_id = create_transaction(
            user_id=1,
            record_type="income",
            amount=100.00,
            title="测试收入"
        )
        print(f"创建交易记录成功: {transaction_id}")
        
        return True
    except Exception as e:
        print(f"测试wallet_dao.py失败: {e}")
        return False

def main():
    """
    主测试函数
    """
    print("开始测试DAO文件...")
    
    tests = [
        test_user_dao,
        test_task_dao,
        test_annotation_dao,
        test_data_package_dao,
        test_wallet_dao
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n=== 测试结果 ===")
    print(f"通过: {passed}/{total}")
    
    if passed == total:
        print("所有测试通过!")
        return 0
    else:
        print("部分测试失败!")
        return 1

if __name__ == "__main__":
    sys.exit(main())