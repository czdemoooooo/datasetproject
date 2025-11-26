
-- 用户表
CREATE TABLE IF NOT EXISTS users (
    user_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '用户ID',
    username VARCHAR(50) NOT NULL COMMENT '用户名',
    password_hash VARCHAR(255) NOT NULL COMMENT '密码',
    avatar VARCHAR(255) DEFAULT '' COMMENT '用户头像URL',
    balance DECIMAL(12,2) DEFAULT 0.00 COMMENT '账户余额',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户信息表';

-- 任务表
CREATE TABLE IF NOT EXISTS tasks (
    task_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '任务ID',
    task_name VARCHAR(100) NOT NULL COMMENT '任务名称',
    task_description TEXT NOT NULL COMMENT '任务说明',
    task_type ENUM('text', 'audio', 'image', 'video') NOT NULL COMMENT '任务类型：text-文字对话, audio-音频录入, image-图片拍摄, video-视频拍摄',
    data_quantity INT UNSIGNED NOT NULL COMMENT '数据总量要求',
    data_quality TEXT NOT NULL COMMENT '数据质量要求',
    delivery_date DATE NOT NULL COMMENT '要求交付日期',
    is_active TINYINT DEFAULT 1 COMMENT '任务是否活跃：1-活跃, 0-不活跃',
    participants INT UNSIGNED DEFAULT 0 COMMENT '参与人数',
    created_by BIGINT UNSIGNED NOT NULL COMMENT '创建任务的用户ID',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='任务信息表';

-- 数据包表
CREATE TABLE IF NOT EXISTS data_packages (
    package_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '数据包ID',
    package_name VARCHAR(100) NOT NULL COMMENT '数据包名称',
    description TEXT NOT NULL COMMENT '数据包描述',
    price DECIMAL(10,2) NOT NULL COMMENT '数据包价格',
    category VARCHAR(50) NOT NULL COMMENT '数据包类别',
    size VARCHAR(20) NOT NULL COMMENT '数据包大小',
    download_count INT UNSIGNED DEFAULT 0 COMMENT '下载次数',
    file_path VARCHAR(255) NOT NULL COMMENT '数据包文件路径',
    created_by BIGINT UNSIGNED NOT NULL COMMENT '创建数据包的用户ID',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='数据包信息表';

-- 收支记录表
CREATE TABLE IF NOT EXISTS financial_records (
    record_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '记录ID',
    user_id BIGINT UNSIGNED NOT NULL COMMENT '用户ID',
    title VARCHAR(100) NOT NULL COMMENT '记录标题',
    amount DECIMAL(10,2) NOT NULL COMMENT '金额',
    record_type ENUM('income', 'expense') NOT NULL COMMENT '记录类型：income-收入, expense-支出',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '记录时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户收支记录表';

-- 收款方式表
CREATE TABLE IF NOT EXISTS payment_methods (
    method_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '收款方式ID',
    user_id BIGINT UNSIGNED NOT NULL COMMENT '用户ID',
    method_type ENUM('alipay', 'wechat') NOT NULL COMMENT '收款方式类型：alipay-支付宝, wechat-微信',
    account_info VARCHAR(255) NOT NULL COMMENT '账户信息（支付宝账号或微信收款码URL）',
    is_default TINYINT DEFAULT 0 COMMENT '是否为默认收款方式：1-是, 0-否',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户收款方式表';

-- 任务参与表
CREATE TABLE IF NOT EXISTS task_participants (
    participation_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '参与记录ID',
    task_id BIGINT UNSIGNED NOT NULL COMMENT '任务ID',
    user_id BIGINT UNSIGNED NOT NULL COMMENT '参与用户ID',
    status ENUM('pending', 'processing', 'completed') DEFAULT 'pending' COMMENT '参与状态：pending-待开始, processing-进行中, completed-已完成',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '参与时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='任务参与记录表';

-- 标注任务表
CREATE TABLE IF NOT EXISTS annotation_tasks (
    annotation_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '标注任务ID',
    task_id BIGINT UNSIGNED NOT NULL COMMENT '关联的任务ID',
    user_id BIGINT UNSIGNED NOT NULL COMMENT '参与标注的用户ID',
    audio_url VARCHAR(255) NOT NULL COMMENT '音频文件URL',
    transcript TEXT COMMENT '标注的转录文本',
    language ENUM('chinese', 'english') DEFAULT 'chinese' COMMENT '语言类型：chinese-中文, english-英文',
    is_completed TINYINT DEFAULT 0 COMMENT '是否已完成：1-是, 0-否',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='音频标注任务表';

-- 订单表
CREATE TABLE IF NOT EXISTS orders (
    order_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '订单ID',
    user_id BIGINT UNSIGNED NOT NULL COMMENT '用户ID',
    package_id BIGINT UNSIGNED NOT NULL COMMENT '数据包ID',
    order_amount DECIMAL(10,2) NOT NULL COMMENT '订单金额',
    order_status ENUM('pending', 'paid', 'cancelled') DEFAULT 'pending' COMMENT '订单状态：pending-待支付, paid-已支付, cancelled-已取消',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    paid_at TIMESTAMP NULL DEFAULT NULL COMMENT '支付时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='数据包购买订单表';

-- 提现申请表
CREATE TABLE IF NOT EXISTS withdrawal_applications (
    application_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY COMMENT '提现申请ID',
    user_id BIGINT UNSIGNED NOT NULL COMMENT '用户ID',
    amount DECIMAL(10,2) NOT NULL COMMENT '提现金额',
    payment_method_id BIGINT UNSIGNED NOT NULL COMMENT '收款方式ID',
    status ENUM('pending', 'approved', 'rejected') DEFAULT 'pending' COMMENT '申请状态：pending-待处理, approved-已批准, rejected-已拒绝',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '申请时间',
    processed_at TIMESTAMP NULL DEFAULT NULL COMMENT '处理时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户提现申请表';
