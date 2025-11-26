<template>
    <view class="myinfo-container">
        <!-- 用户信息区域 -->
        <view class="user-info-section">
            <view class="avatar">
                <image :src="userInfo.avatar || '/static/logo.png'" mode="aspectFill"></image>
            </view>
            <view class="user-details">
                <text class="username">{{userInfo.username || '用户名'}}</text>
                <text class="user-id">ID: {{userInfo.userId || '000000'}}</text>
            </view>
        </view>
        
        <!-- 余额显示区域 -->
        <view class="balance-section" @click="goToWallet">
            <text class="balance-label">账户余额</text>
            <text class="balance-amount">¥{{balance.toFixed(2)}}</text>
            <text class="balance-arrow">›</text>
        </view>
        
        <!-- 功能按钮区域 -->
        <view class="buttons-section">
            <view class="button-item" @click="goToWallet">
                <view class="button-icon">
                    <text class="iconfont icon-wallet">💰</text>
                </view>
                <text class="button-text">我的钱包</text>
                <text class="arrow">›</text>
            </view>
            
            <view class="button-item" @click="contactCustomerService">
                <view class="button-icon">
                    <text class="iconfont icon-service">💬</text>
                </view>
                <text class="button-text">在线客服</text>
                <text class="arrow">›</text>
            </view>
            
            <view class="button-item" @click="inviteFriends">
                <view class="button-icon">
                    <text class="iconfont icon-invite">👥</text>
                </view>
                <text class="button-text">好友邀请</text>
                <text class="arrow">›</text>
            </view>
            
            <view class="button-item" @click="logout">
                <view class="button-icon">
                    <text class="iconfont icon-logout">🚪</text>
                </view>
                <text class="button-text" style="color: #ff4d4f;">退出登录</text>
                <text class="arrow">›</text>
            </view>
        </view>
    </view>
</template>

<script>
    import { mapMutations } from 'vuex'
    export default {
        data() {
            return {
                userInfo: {
                    username: '张三',
                    userId: '123456',
                    avatar: ''
                },
                balance: 1000.50,
                errMsg: ''
            }
        },
        onLoad(query) {
            // 实际项目中可能从接口获取用户信息和余额
            this.errMsg = query.errMsg || '';
            this.loadUserData();
        },
        methods: {
            ...mapMutations(['login']),
            loadUserData() {
                // 模拟从服务器获取用户数据
                // 实际项目中应该调用接口
                console.log('加载用户数据');
            },
            goToWallet() {
                // 跳转到钱包页面
                uni.navigateTo({
                    url: '/pages/datasetpage/myinfo/money'
                });
            },
            contactCustomerService() {
                // 联系在线客服
                uni.showToast({
                    title: '联系在线客服',
                    icon: 'none'
                });
                // 实际项目中可能跳转到客服页面或调用客服SDK
            },
            inviteFriends() {
                // 好友邀请功能
                uni.showToast({
                    title: '邀请好友',
                    icon: 'none'
                });
                // 实际项目中可能弹出分享面板或跳转到邀请页面
            },
            logout() {
                // 退出登录功能
                uni.showModal({
                    title: '退出登录',
                    content: '确定要退出登录吗？',
                    success: (res) => {
                        if (res.confirm) {
                            // 清除本地存储的用户信息
                            uni.removeStorageSync('userInfo');
                            uni.removeStorageSync('token');
                            
                            // 显示退出成功提示
                            uni.showToast({
                                title: '退出成功',
                                icon: 'success'
                            });
                            
                            // 更新Vuex中的登录状态
                            this.login(false);
                            
                            // 延迟跳转到登录页面
                            setTimeout(() => {
                                uni.reLaunch({
                                    url: '/pages/API/login/login' // 更新为正确的登录页面路径
                                });
                            }, 1500);
                        }
                    }
                });
            }
        }
    }
</script>

<style scoped>
    .myinfo-container {
        padding: 20rpx;
        background-color: #f5f5f5;
        min-height: 100vh;
    }
    
    /* 用户信息区域 */
    .user-info-section {
        display: flex;
        align-items: center;
        padding: 30rpx;
        background-color: #fff;
        border-radius: 12rpx;
        margin-bottom: 20rpx;
    }
    
    .avatar {
        width: 120rpx;
        height: 120rpx;
        border-radius: 50%;
        overflow: hidden;
        margin-right: 20rpx;
    }
    
    .avatar image {
        width: 100%;
        height: 100%;
    }
    
    .user-details {
        flex: 1;
    }
    
    .username {
        font-size: 36rpx;
        font-weight: bold;
        color: #333;
        display: block;
        margin-bottom: 8rpx;
    }
    
    .user-id {
        font-size: 28rpx;
        color: #999;
    }
    
    /* 余额显示区域 */
    .balance-section {
        padding: 40rpx 30rpx;
        background-color: #fff;
        border-radius: 12rpx;
        margin-bottom: 20rpx;
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        position: relative;
    }
    
    .balance-label {
        font-size: 28rpx;
        color: #666;
        display: block;
        margin-bottom: 10rpx;
    }
    
    .balance-amount {
        font-size: 48rpx;
        font-weight: bold;
        color: #ff6633;
    }
    
    .balance-arrow {
        position: absolute;
        right: 30rpx;
        top: 50%;
        transform: translateY(-50%);
        font-size: 36rpx;
        color: #ccc;
    }
    
    /* 功能按钮区域 */
    .buttons-section {
        background-color: #fff;
        border-radius: 12rpx;
        overflow: hidden;
    }
    
    .button-item {
        display: flex;
        align-items: center;
        padding: 30rpx;
        border-bottom: 1rpx solid #f0f0f0;
    }
    
    .button-item:last-child {
        border-bottom: none;
    }
    
    .button-icon {
        width: 60rpx;
        height: 60rpx;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-right: 20rpx;
    }
    
    .button-text {
        flex: 1;
        font-size: 32rpx;
        color: #333;
    }
    
    .arrow {
        font-size: 36rpx;
        color: #ccc;
    }
</style>
