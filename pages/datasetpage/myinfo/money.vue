<template>
    <view class="money-container">
        <!-- 余额显示区域 -->
        <view class="balance-section">
            <view class="balance-header">
                <text class="balance-label">账户余额</text>
            </view>
            <text class="balance-amount">¥{{balance.toFixed(2)}}</text>
            <button class="withdraw-btn" @click="showWithdrawModal">提现</button>
        </view>
        <!-- 收支明细 -->
        <view class="record-section">
            <view class="section-header">
                <text class="section-title">收支明细</text>
                <text class="more" @click="viewAllRecords">查看全部 ›</text>
            </view>
            <view class="records-list">
                <view class="record-item" v-for="(record, index) in recentRecords" :key="index">
                    <view class="record-info">
                        <text class="record-title">{{record.title}}</text>
                        <text class="record-time">{{record.time}}</text>
                    </view>
                    <text class="record-amount" :class="record.type === 'income' ? 'income' : 'expense'">
                        {{record.type === 'income' ? '+' : '-'}}¥{{record.amount.toFixed(2)}}
                    </text>
                </view>
                <view class="no-record" v-if="recentRecords.length === 0">
                    <text>暂无收支记录</text>
                </view>
            </view>
        </view>
        <!-- 收款方式设置 -->
        <view class="payment-section">
            <view class="section-header">
                <text class="section-title">收款方式</text>
            </view>
            <!-- 支付宝绑定 -->
            <view class="payment-item" @click="bindAlipay">
                <view class="payment-info">
                    <view class="payment-icon">
                        <text class="icon">💳</text>
                    </view>
                    <view class="payment-details">
                        <text class="payment-name">支付宝</text>
                        <text class="payment-status">{{alipayAccount ? '已绑定' : '未绑定'}}</text>
                    </view>
                </view>
                <text class="arrow">›</text>
            </view>
            <!-- 微信收款码绑定 -->
            <view class="payment-item" @click="bindWechatQR">
                <view class="payment-info">
                    <view class="payment-icon">
                        <text class="icon">💚</text>
                    </view>
                    <view class="payment-details">
                        <text class="payment-name">微信收款码</text>
                        <text class="payment-status">{{wechatQRCode ? '已绑定' : '未绑定'}}</text>
                    </view>
                </view>
                <text class="arrow">›</text>
            </view>
        </view>
        <!-- 提现弹窗 -->
        <uni-popup ref="withdrawPopup" type="bottom">
            <view class="withdraw-modal">
                <view class="modal-header">
                    <text class="modal-title">申请提现</text>
                    <text class="modal-close" @click="closeWithdrawModal">✕</text>
                </view>
                <view class="modal-content">
                    <text class="withdraw-balance">可提现余额：¥{{balance.toFixed(2)}}</text>
                    <view class="amount-input">
                        <text class="currency">¥</text>
                        <input type="digit" v-model="withdrawAmount" placeholder="请输入提现金额" />
                    </view>
                    <view class="quick-amounts">
                        <text 
                            v-for="amount in quickAmounts" 
                            :key="amount"
                            @click="setQuickAmount(amount)"
                            :class="withdrawAmount === amount.toString() ? 'active' : ''"
                        >
                            ¥{{amount}}
                        </text>
                    </view>
                    <view class="payment-method">
                        <text class="method-label">提现方式：</text>
                        <text class="method-value">{{selectedPaymentMethod}}</text>
                    </view>
                    <button class="confirm-btn" @click="confirmWithdraw">确认提现</button>
                </view>
            </view>
        </uni-popup>
    </view>
</template>

<script>
    export default {
        data() {
            return {
                balance: 1000.50,
                recentRecords: [
                    {
                        title: '完成文字对话任务',
                        time: '2024-01-20 15:30',
                        amount: 50.00,
                        type: 'income'
                    },
                    {
                        title: '提现到支付宝',
                        time: '2024-01-19 10:15',
                        amount: 200.00,
                        type: 'expense'
                    },
                    {
                        title: '完成音频录入任务',
                        time: '2024-01-18 18:45',
                        amount: 80.00,
                        type: 'income'
                    }
                ],
                alipayAccount: 'zhangsan@example.com',
                wechatQRCode: '',
                withdrawAmount: '',
                quickAmounts: [100, 200, 500, 1000],
                selectedPaymentMethod: '支付宝'
            }
        },
        onLoad() {
            this.loadWalletData();
        },
        methods: {
            loadWalletData() {
                // 实际项目中应该从服务器加载钱包数据
                console.log('加载钱包数据');
            },
            showWithdrawModal() {
                // 检查是否有已绑定的收款方式
                if (!this.alipayAccount && !this.wechatQRCode) {
                    uni.showToast({
                        title: '请先绑定收款方式',
                        icon: 'none'
                    });
                    return;
                }
                
                // 确定默认提现方式
                if (this.alipayAccount) {
                    this.selectedPaymentMethod = '支付宝';
                } else {
                    this.selectedPaymentMethod = '微信收款码';
                }
                
                this.$refs.withdrawPopup.open();
            },
            closeWithdrawModal() {
                this.$refs.withdrawPopup.close();
            },
            setQuickAmount(amount) {
                this.withdrawAmount = amount.toString();
            },
            confirmWithdraw() {
                const amount = parseFloat(this.withdrawAmount);
                if (!amount || amount <= 0) {
                    uni.showToast({
                        title: '请输入有效金额',
                        icon: 'none'
                    });
                    return;
                }
                if (amount > this.balance) {
                    uni.showToast({
                        title: '余额不足',
                        icon: 'none'
                    });
                    return;
                }
                
                // 模拟提现请求
                uni.showLoading({
                    title: '处理中...'
                });
                
                setTimeout(() => {
                    uni.hideLoading();
                    this.balance -= amount;
                    this.closeWithdrawModal();
                    uni.showToast({
                        title: '提现申请成功',
                        icon: 'success'
                    });
                    
                    // 添加提现记录
                    this.recentRecords.unshift({
                        title: '提现到' + this.selectedPaymentMethod,
                        time: this.formatDate(new Date()),
                        amount: amount,
                        type: 'expense'
                    });
                    
                    // 清空输入
                    this.withdrawAmount = '';
                }, 1500);
            },
            bindAlipay() {
                // 跳转到支付宝绑定页面或弹出绑定输入
                if (this.alipayAccount) {
                    uni.showModal({
                        title: '支付宝账号',
                        content: this.alipayAccount,
                        confirmText: '修改',
                        success: (res) => {
                            if (res.confirm) {
                                this.showAlipayBindModal();
                            }
                        }
                    });
                } else {
                    this.showAlipayBindModal();
                }
            },
            bindWechatQR() {
                // 微信收款码绑定
                uni.chooseImage({
                    count: 1,
                    success: (res) => {
                        // 模拟上传收款码
                        this.wechatQRCode = res.tempFilePaths[0];
                        uni.showToast({
                            title: '微信收款码绑定成功',
                            icon: 'success'
                        });
                    }
                });
            },
            showAlipayBindModal() {
                // 直接使用输入框模态框，简化交互流程
                uni.showModal({
                    title: '绑定支付宝账号',
                    content: '',
                    editable: true,
                    placeholderText: '请输入支付宝账号',
                    value: this.alipayAccount || '',
                    showCancel: true,
                    success: (res) => {
                        if (res.confirm) {
                            // 确保内容有效
                            if (res.content && res.content.trim()) {
                                this.alipayAccount = res.content.trim();
                                uni.showToast({
                                    title: '支付宝账号更新成功',
                                    icon: 'success'
                                });
                            } else {
                                uni.showToast({
                                    title: '账号不能为空',
                                    icon: 'none'
                                });
                            }
                        }
                    }
                });
            },
            viewAllRecords() {
                // 查看全部收支记录
                uni.showToast({
                    title: '查看全部记录',
                    icon: 'none'
                });
            },
            formatDate(date) {
                const y = date.getFullYear();
                const m = String(date.getMonth() + 1).padStart(2, '0');
                const d = String(date.getDate()).padStart(2, '0');
                const h = String(date.getHours()).padStart(2, '0');
                const min = String(date.getMinutes()).padStart(2, '0');
                return `${y}-${m}-${d} ${h}:${min}`;
            }
        }
    }
</script>

<style scoped>
    .money-container {
        padding: 20rpx;
        background-color: #f5f5f5;
        min-height: 100vh;
    }
    
    /* 余额显示区域 */
    .balance-section {
        background: linear-gradient(135deg, #1989fa 0%, #1989fa 100%);
        padding: 40rpx;
        border-radius: 12rpx;
        text-align: center;
        color: #fff;
        margin-bottom: 20rpx;
    }
    
    .balance-header {
        margin-bottom: 20rpx;
    }
    
    .balance-label {
        font-size: 28rpx;
        opacity: 0.9;
    }
    
    .balance-amount {
        font-size: 64rpx;
        font-weight: bold;
        display: block;
        margin-bottom: 30rpx;
    }
    
    .withdraw-btn {
        background-color: #fff;
        color: #1989fa;
        font-size: 28rpx;
        padding: 15rpx 60rpx;
        border-radius: 30rpx;
        border: none;
        font-weight: 500;
    }
    
    /* 通用区块样式 */
    .record-section,
    .payment-section {
        background-color: #fff;
        border-radius: 12rpx;
        padding: 30rpx;
        margin-bottom: 20rpx;
    }
    
    .section-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 20rpx;
        padding-bottom: 20rpx;
        border-bottom: 1rpx solid #f0f0f0;
    }
    
    .section-title {
        font-size: 32rpx;
        font-weight: bold;
        color: #333;
    }
    
    .more {
        font-size: 28rpx;
        color: #999;
    }
    
    /* 收支记录列表 */
    .records-list {
        margin-top: 10rpx;
    }
    
    .record-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 20rpx 0;
        border-bottom: 1rpx solid #f8f8f8;
    }
    
    .record-item:last-child {
        border-bottom: none;
    }
    
    .record-info {
        flex: 1;
    }
    
    .record-title {
        font-size: 32rpx;
        color: #333;
        display: block;
        margin-bottom: 8rpx;
    }
    
    .record-time {
        font-size: 24rpx;
        color: #999;
    }
    
    .record-amount {
        font-size: 32rpx;
        font-weight: 500;
    }
    
    .record-amount.income {
        color: #07c160;
    }
    
    .record-amount.expense {
        color: #f76260;
    }
    
    .no-record {
        text-align: center;
        padding: 40rpx 0;
        color: #999;
        font-size: 28rpx;
    }
    
    /* 收款方式设置 */
    .payment-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 30rpx 0;
        border-bottom: 1rpx solid #f8f8f8;
    }
    
    .payment-item:last-child {
        border-bottom: none;
    }
    
    .payment-info {
        display: flex;
        align-items: center;
        flex: 1;
    }
    
    .payment-icon {
        width: 60rpx;
        height: 60rpx;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-right: 20rpx;
    }
    
    .icon {
        font-size: 40rpx;
    }
    
    .payment-details {
        flex: 1;
    }
    
    .payment-name {
        font-size: 32rpx;
        color: #333;
        display: block;
        margin-bottom: 4rpx;
    }
    
    .payment-status {
        font-size: 24rpx;
        color: #999;
    }
    
    .arrow {
        font-size: 36rpx;
        color: #ccc;
    }
    
    /* 提现弹窗样式 */
    .withdraw-modal {
        background-color: #fff;
        border-radius: 16rpx 16rpx 0 0;
        padding-bottom: 40rpx;
    }
    
    .modal-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 30rpx;
        border-bottom: 1rpx solid #f0f0f0;
    }
    
    .modal-title {
        font-size: 36rpx;
        font-weight: bold;
        color: #333;
    }
    
    .modal-close {
        font-size: 40rpx;
        color: #999;
        padding: 10rpx;
    }
    
    .modal-content {
        padding: 30rpx;
    }
    
    .withdraw-balance {
        font-size: 28rpx;
        color: #666;
        display: block;
        margin-bottom: 30rpx;
    }
    
    .amount-input {
        display: flex;
        align-items: center;
        margin-bottom: 30rpx;
    }
    
    .currency {
        font-size: 40rpx;
        font-weight: bold;
        color: #333;
        margin-right: 10rpx;
    }
    
    .amount-input input {
        flex: 1;
        font-size: 40rpx;
        padding: 0;
        color: #333;
    }
    
    .quick-amounts {
        display: flex;
        justify-content: space-between;
        margin-bottom: 30rpx;
    }
    
    .quick-amounts text {
        font-size: 28rpx;
        padding: 15rpx 30rpx;
        background-color: #f5f5f5;
        border-radius: 8rpx;
        color: #666;
    }
    
    .quick-amounts text.active {
        background-color: #1989fa;
        color: #fff;
    }
    
    .payment-method {
        display: flex;
        align-items: center;
        margin-bottom: 40rpx;
    }
    
    .method-label {
        font-size: 28rpx;
        color: #666;
        margin-right: 10rpx;
    }
    
    .method-value {
        font-size: 28rpx;
        color: #333;
        font-weight: 500;
    }
    
    .confirm-btn {
        background-color: #1989fa;
        color: #fff;
        border: none;
        border-radius: 8rpx;
        padding: 25rpx 0;
        font-size: 32rpx;
        font-weight: 500;
    }
</style>