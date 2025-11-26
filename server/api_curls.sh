#!/bin/bash

# API CURL 命令集合
# 服务器地址: http://localhost:30006

# ----------------------
# 用户API (user_api)
# ----------------------

# 用户登录
echo "用户登录:"
curl -X POST http://localhost:30006/user_api/login \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "123456"}'

echo -e "\n"

# 用户注册
echo "用户注册:"
curl -X POST http://localhost:30006/user_api/register \
  -H "Content-Type: application/json" \
  -d '{"username": "newuser", "password": "123456"}'

echo -e "\n"

# 获取用户信息
echo "获取用户信息:"
curl -X POST http://localhost:30006/user_api/info \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1}'

echo -e "\n"

# 更新用户信息
echo "更新用户信息:"
curl -X POST http://localhost:30006/user_api/update \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "email": "updated@example.com", "phone": "13800138000"}'

echo -e "\n"

# ----------------------
# 任务API (task_api)
# ----------------------

# 创建任务
echo "创建任务:"
curl -X POST http://localhost:30006/task_api/create \
  -H "Content-Type: application/json" \
  -d '{"task_type": "text", "title": "新任务", "description": "任务描述", "data_quality": "高质量数据", "delivery_date": "2023-12-31", "user_id": 1}'

echo -e "\n"

# 获取任务列表
echo "获取任务列表:"
curl -X POST http://localhost:30006/task_api/list \
  -H "Content-Type: application/json" \
  -d '{"page": 1, "page_size": 10}'

echo -e "\n"

# 获取任务详情
echo "获取任务详情:"
curl -X POST http://localhost:30006/task_api/detail \
  -H "Content-Type: application/json" \
  -d '{"task_id": 1}'

echo -e "\n"

# 更新任务状态
echo "更新任务状态:"
curl -X POST http://localhost:30006/task_api/update_status \
  -H "Content-Type: application/json" \
  -d '{"task_id": 1, "status": "completed"}'

echo -e "\n"

# 获取用户相关的任务
echo "获取用户相关的任务:"
curl -X POST http://localhost:30006/task_api/user_tasks \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "page": 1, "page_size": 10}'

echo -e "\n"

# ----------------------
# 标注任务API (annotation_api)
# ----------------------

# 创建标注任务
echo "创建标注任务:"
curl -X POST http://localhost:30006/annotation_api/create \
  -H "Content-Type: application/json" \
  -d '{"task_name": "图像标注任务", "description": "标注图像中的物体", "user_id": 1, "task_id": 1, "audio_url": "http://example.com/audio.mp3", "language": "zh"}'

echo -e "\n"

# 获取用户的标注任务列表
echo "获取用户的标注任务列表:"
curl -X POST http://localhost:30006/annotation_api/list \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "page": 1, "page_size": 10}'

echo -e "\n"

# 获取标注任务详情
echo "获取标注任务详情:"
curl -X POST http://localhost:30006/annotation_api/detail \
  -H "Content-Type: application/json" \
  -d '{"annotation_id": 1}'

echo -e "\n"

# 提交标注结果
echo "提交标注结果:"
curl -X POST http://localhost:30006/annotation_api/submit \
  -H "Content-Type: application/json" \
  -d '{"annotation_id": 1, "user_id": 1, "transcript": "标注结果", "is_completed": true}'

echo -e "\n"

# 更新标注任务状态
echo "更新标注任务状态:"
curl -X POST http://localhost:30006/annotation_api/update_status \
  -H "Content-Type: application/json" \
  -d '{"annotation_id": 1, "is_completed": false}'

echo -e "\n"

# ----------------------
# 数据包API (data_package_api)
# ----------------------

# 获取数据包列表
echo "获取数据包列表:"
curl -X POST http://localhost:30006/data_package_api/list \
  -H "Content-Type: application/json" \
  -d '{"page": 1, "page_size": 10, "category": "image"}'

echo -e "\n"

# 获取数据包详情
echo "获取数据包详情:"
curl -X POST http://localhost:30006/data_package_api/detail \
  -H "Content-Type: application/json" \
  -d '{"package_id": 1}'

echo -e "\n"

# 购买数据包
echo "购买数据包:"
curl -X POST http://localhost:30006/data_package_api/buy \
  -H "Content-Type: application/json" \
  -d '{"package_id": 1, "user_id": 1}'

echo -e "\n"

# 下载数据包
echo "下载数据包:"
curl -X POST http://localhost:30006/data_package_api/download \
  -H "Content-Type: application/json" \
  -d '{"package_id": 1, "user_id": 1}'

echo -e "\n"

# 获取用户已购买的数据包
echo "获取用户已购买的数据包:"
curl -X POST http://localhost:30006/data_package_api/purchased \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "page": 1, "page_size": 10}'

echo -e "\n"

# 添加数据包
echo "添加数据包:"
curl -X POST http://localhost:30006/data_package_api/create \
  -H "Content-Type: application/json" \
  -d '{"package_name": "测试数据包", "description": "这是一个测试数据包", "category": "text", "size": "10MB", "price": 100.00, "file_path": "/path/to/data.txt", "created_by": 1}'

echo -e "\n"

# ----------------------
# 钱包API (wallet_api)
# ----------------------

# 获取用户余额
echo "获取用户余额:"
curl -X POST http://localhost:30006/wallet_api/balance \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1}'

echo -e "\n"

# 充值余额
echo "充值余额:"
curl -X POST http://localhost:30006/wallet_api/recharge \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "amount": 100, "method": "alipay"}'

echo -e "\n"

# 获取用户交易记录
echo "获取用户交易记录:"
curl -X POST http://localhost:30006/wallet_api/transactions \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "page": 1, "page_size": 10}'

echo -e "\n"

# 创建提现申请
echo "创建提现申请:"
curl -X POST http://localhost:30006/wallet_api/withdraw \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "amount": 50, "payment_method_id": 1}'

echo -e "\n"

# 获取用户提现记录
echo "获取用户提现记录:"
curl -X POST http://localhost:30006/wallet_api/withdrawals \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "page": 1, "page_size": 10}'

echo -e "\n"

# ----------------------
# 测试API (test_api)
# ----------------------

# 测试接口
echo "测试接口:"
curl -X GET http://localhost:30006/test_api/test

echo -e "\n"

# SQL测试用户登录
echo "SQL测试用户登录:"
curl -X POST http://localhost:30006/test_api/sqltestuser_login \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "123456"}'

echo -e "\n"

# SQL测试用户注册
echo "SQL测试用户注册:"
curl -X POST http://localhost:30006/test_api/sqltestuser_register \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "password": "123456"}'

echo -e "\n"