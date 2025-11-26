# API 文档

## 项目概述

这是一个数据集平台的后端API服务，提供用户管理、任务管理、标注任务管理、数据包管理和钱包管理等功能。

## 服务器配置

- **服务器地址**: http://localhost:30006
- **启动命令**: `python main.py`
- **端口**: 30006
- **调试模式**: 开启

## API 结构

API采用模块化设计，每个功能模块对应一个API蓝图，具有独立的路由前缀：

| 模块名称 | 路由前缀 | 文件位置 |
|---------|---------|---------|
| 用户API | `/user_api` | `api/user_api.py` |
| 任务API | `/task_api` | `api/task_api.py` |
| 标注任务API | `/annotation_api` | `api/annotation_api.py` |
| 数据包API | `/data_package_api` | `api/data_package_api.py` |
| 钱包API | `/wallet_api` | `api/wallet_api.py` |
| 测试API | `/test_api` | `api/test_api.py` |

## API 列表

### 1. 用户API (user_api)

#### 登录
- **路径**: `/user_api/login`
- **方法**: POST
- **参数**: `username`, `password`
- **返回**: 用户信息和登录状态

#### 注册
- **路径**: `/user_api/register`
- **方法**: POST
- **参数**: `username`, `password`, `email`, `role`
- **返回**: 注册结果

#### 获取用户信息
- **路径**: `/user_api/info`
- **方法**: POST
- **参数**: `user_id`
- **返回**: 用户详细信息

#### 更新用户信息
- **路径**: `/user_api/update`
- **方法**: POST
- **参数**: `user_id`, `email`, `phone` (可选)
- **返回**: 更新结果

### 2. 任务API (task_api)

#### 创建任务
- **路径**: `/task_api/create`
- **方法**: POST
- **参数**: `title`, `description`, `user_id`, `status`
- **返回**: 创建结果

#### 获取任务列表
- **路径**: `/task_api/list`
- **方法**: POST
- **参数**: `page`, `page_size` (可选)
- **返回**: 任务列表

#### 获取任务详情
- **路径**: `/task_api/detail`
- **方法**: POST
- **参数**: `task_id`
- **返回**: 任务详细信息

#### 更新任务状态
- **路径**: `/task_api/update_status`
- **方法**: POST
- **参数**: `task_id`, `status`
- **返回**: 更新结果

#### 获取用户相关任务
- **路径**: `/task_api/user_tasks`
- **方法**: POST
- **参数**: `user_id`, `page`, `page_size` (可选)
- **返回**: 用户任务列表

### 3. 标注任务API (annotation_api)

#### 创建标注任务
- **路径**: `/annotation_api/create`
- **方法**: POST
- **参数**: `title`, `description`, `user_id`, `task_id`
- **返回**: 创建结果

#### 获取标注任务列表
- **路径**: `/annotation_api/list`
- **方法**: POST
- **参数**: `user_id`, `page`, `page_size` (可选)
- **返回**: 标注任务列表

#### 获取标注任务详情
- **路径**: `/annotation_api/detail`
- **方法**: POST
- **参数**: `annotation_id`
- **返回**: 标注任务详细信息

#### 提交标注结果
- **路径**: `/annotation_api/submit`
- **方法**: POST
- **参数**: `annotation_id`, `user_id`, `result`, `status`
- **返回**: 提交结果

#### 更新标注任务状态
- **路径**: `/annotation_api/update_status`
- **方法**: POST
- **参数**: `annotation_id`, `status`
- **返回**: 更新结果

### 4. 数据包API (data_package_api)

#### 获取数据包列表
- **路径**: `/data_package_api/list`
- **方法**: POST
- **参数**: `page`, `page_size`, `category` (可选)
- **返回**: 数据包列表

#### 获取数据包详情
- **路径**: `/data_package_api/detail`
- **方法**: POST
- **参数**: `package_id`
- **返回**: 数据包详细信息

#### 购买数据包
- **路径**: `/data_package_api/buy`
- **方法**: POST
- **参数**: `package_id`, `user_id`
- **返回**: 购买结果

#### 下载数据包
- **路径**: `/data_package_api/download`
- **方法**: POST
- **参数**: `package_id`, `user_id`
- **返回**: 下载链接

#### 获取用户已购买数据包
- **路径**: `/data_package_api/purchased`
- **方法**: POST
- **参数**: `user_id`, `page`, `page_size` (可选)
- **返回**: 已购买数据包列表

### 5. 钱包API (wallet_api)

#### 获取用户余额
- **路径**: `/wallet_api/balance`
- **方法**: POST
- **参数**: `user_id`
- **返回**: 用户余额

#### 充值余额
- **路径**: `/wallet_api/recharge`
- **方法**: POST
- **参数**: `user_id`, `amount`, `method`
- **返回**: 充值结果

#### 获取用户交易记录
- **路径**: `/wallet_api/transactions`
- **方法**: POST
- **参数**: `user_id`, `page`, `page_size` (可选)
- **返回**: 交易记录列表

#### 创建提现申请
- **路径**: `/wallet_api/withdraw`
- **方法**: POST
- **参数**: `user_id`, `amount`, `bank_account`
- **返回**: 提现申请结果

#### 获取用户提现记录
- **路径**: `/wallet_api/withdrawals`
- **方法**: POST
- **参数**: `user_id`, `page`, `page_size` (可选)
- **返回**: 提现记录列表

## 使用说明

### 1. 启动服务器

在服务器目录下执行以下命令启动API服务：

```bash
python main.py
```

### 2. 测试API

可以使用提供的 `api_curls.sh` 脚本测试所有API。该脚本包含了每个API的curl命令示例。

#### 运行curl脚本

在Linux/Mac环境下：

```bash
chmod +x api_curls.sh
./api_curls.sh
```

在Windows环境下，可以使用Git Bash或Cygwin运行该脚本，或者直接复制单个curl命令到命令行执行。

### 3. 自定义测试

每个API的curl命令都可以根据实际需求进行修改，主要修改以下部分：

- 请求方法（GET/POST）
- 请求参数（JSON数据）
- 请求头（如需要）

## 数据格式

所有API均使用JSON格式进行数据交互：

### 请求格式

```json
{
  "param1": "value1",
  "param2": "value2"
}
```

### 响应格式

```json
{
  "code": 20000,
  "err": 0,
  "message": "操作成功",
  "data": {
    // 响应数据
  }
}
```

- `code`: 响应状态码，20000表示成功
- `err`: 错误码，0表示无错误
- `message`: 响应消息
- `data`: 响应数据（根据API不同而不同）

## 错误处理

当API调用失败时，会返回相应的错误信息：

```json
{
  "err": 1,
  "message": "错误描述"
}
```

常见错误码：
- `err: 1`: 参数错误
- `err: 2`: 资源不存在
- `err: 3`: 用户不存在
- `err: 4`: 余额不足

## 开发说明

### 项目结构

```
server/
├── api/              # API层
├── server/           # 服务层
├── dao/              # 数据访问层
├── config/           # 配置文件
├── main.py           # 主程序入口
├── api_curls.sh      # API测试脚本
└── API_README.md     # API文档
```

### 技术栈

- **框架**: Flask
- **数据库**: MySQL
- **跨域支持**: Flask-CORS
- **调试工具**: Flask Debugger

## 注意事项

1. 本服务仅用于开发测试，请勿在生产环境中直接使用
2. 生产环境需关闭调试模式，并配置合适的安全措施
3. 数据库连接信息请在 `config/configs.py` 中配置
4. 所有API均采用POST方法接收参数（包括查询类接口）
5. 部分API可能需要用户登录后才能访问（根据实际业务逻辑）

## 版本历史

- v1.0: 初始版本，包含所有基础功能API
