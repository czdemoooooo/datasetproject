<template>
    <view class="container">
        <!-- 页面标题 -->
        <view class="header">
            <text class="header-title">数据商城</text>
        </view>
        
        <!-- 搜索栏 -->
        <view class="search-bar">
            <uni-search-bar placeholder="搜索数据包" v-model="searchQuery" @confirm="onSearch" />
        </view>
        
        <!-- 数据包列表 -->
        <view class="data-list">
            <view v-for="(item, index) in filteredDataList" :key="index" class="data-item">
                <view class="data-info">
                    <view class="data-header">
                        <text class="data-name">{{item.name}}</text>
                        <text class="data-price">{{item.price}} ¥</text>
                    </view>
                    <text class="data-description">{{item.description}}</text>
                    <view class="data-meta">
                        <text class="data-category">{{item.category}}</text>
                        <text class="data-size">{{item.size}}</text>
                        <text class="data-count">{{item.downloadCount}} 次下载</text>
                    </view>
                </view>
                <view class="action-buttons">
                    <button class="buy-button" @tap="buyDataPackage(item)">购买</button>
                </view>
            </view>
            
            <!-- 空状态 -->
            <view v-if="filteredDataList.length === 0" class="empty-state">
                <text class="empty-text">暂无匹配的数据包</text>
            </view>
        </view>
    </view>
</template>

<script>
    export default {
        data() {
            return {
                searchQuery: '',
                dataList: [
                    {
                        id: 1,
                        name: '中文语音识别数据集',
                        description: '包含10万条高质量中文语音数据，涵盖不同场景和口音，适用于语音识别模型训练。',
                        price: 999,
                        category: '语音数据',
                        size: '50GB',
                        downloadCount: 1532
                    },
                    {
                        id: 2,
                        name: '电商商品图像数据集',
                        description: '20万张电商商品高清图片，包含服装、电子产品、家居用品等多个类别，已标注详细属性。',
                        price: 1299,
                        category: '图像数据',
                        size: '200GB',
                        downloadCount: 896
                    },
                    {
                        id: 3,
                        name: '金融市场交易数据',
                        description: '近5年股票、期货、外汇等金融市场交易数据，包含分钟级K线和交易量信息。',
                        price: 1999,
                        category: '金融数据',
                        size: '1TB',
                        downloadCount: 427
                    },
                    {
                        id: 4,
                        name: '医疗影像数据集',
                        description: '包含CT、MRI、X光等多种医疗影像，共5万张，已由专业医生标注诊断结果。',
                        price: 2499,
                        category: '医疗数据',
                        size: '300GB',
                        downloadCount: 235
                    },
                    {
                        id: 5,
                        name: '社交媒体评论文本集',
                        description: '从主流社交平台采集的100万条评论文本，包含情感倾向标注，适用于NLP模型训练。',
                        price: 799,
                        category: '文本数据',
                        size: '50GB',
                        downloadCount: 2108
                    }
                ]
            }
        },
        computed: {
            // 根据搜索词过滤数据列表
            filteredDataList() {
                if (!this.searchQuery) {
                    return this.dataList;
                }
                const query = this.searchQuery.toLowerCase();
                return this.dataList.filter(item => 
                    item.name.toLowerCase().includes(query) || 
                    item.description.toLowerCase().includes(query) ||
                    item.category.toLowerCase().includes(query)
                );
            }
        },
        onLoad() {
            // 页面加载时可以从服务器获取真实数据
            this.loadDataPackages();
        },
        methods: {
            // 加载数据包列表
            loadDataPackages() {
                // 这里可以添加实际的API调用逻辑
                // 目前使用的是模拟数据
                console.log('加载数据包列表');
            },
            
            // 搜索功能
            onSearch() {
                console.log('搜索:', this.searchQuery);
                // 搜索逻辑已在computed中处理
            },
            
            // 购买数据包
            buyDataPackage(item) {
                uni.showModal({
                    title: '确认购买',
                    content: `确定要购买「${item.name}」吗？\n价格：${item.price} ¥`,
                    success: (res) => {
                        if (res.confirm) {
                            // 这里可以添加实际的购买逻辑
                            uni.showToast({
                                title: '购买成功',
                                icon: 'success'
                            });
                            console.log('购买数据包:', item.name);
                        }
                    }
                });
            }
        }
    }
</script>

<style scoped>
    .container {
        padding: 20rpx;
        background-color: #f5f5f5;
        min-height: 100vh;
    }
    
    .header {
        text-align: center;
        margin-bottom: 30rpx;
    }
    
    .header-title {
        font-size: 40rpx;
        font-weight: bold;
        color: #333;
    }
    
    .search-bar {
        margin-bottom: 30rpx;
        background-color: #fff;
        padding: 10rpx;
        border-radius: 10rpx;
    }
    
    .data-list {
        display: flex;
        flex-direction: column;
        gap: 20rpx;
    }
    
    .data-item {
        background-color: #fff;
        padding: 30rpx;
        border-radius: 15rpx;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.05);
        transition: transform 0.2s;
    }
    
    .data-item:active {
        transform: scale(0.98);
    }
    
    .data-info {
        flex: 1;
        margin-right: 20rpx;
    }
    
    .data-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10rpx;
    }
    
    .data-name {
        font-size: 36rpx;
        font-weight: bold;
        color: #333;
    }
    
    .data-price {
        font-size: 32rpx;
        font-weight: bold;
        color: #e64340;
    }
    
    .data-description {
        font-size: 28rpx;
        color: #666;
        margin-bottom: 20rpx;
        line-height: 1.5;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    
    .data-meta {
        display: flex;
        gap: 20rpx;
        font-size: 24rpx;
        color: #999;
    }
    
    .action-buttons {
        display: flex;
        gap: 10rpx;
    }
    
    .buy-button {
        background-color: #007aff;
        color: #fff;
        border: none;
        padding: 20rpx 40rpx;
        border-radius: 30rpx;
        font-size: 28rpx;
        font-weight: bold;
    }
    
    .buy-button:active {
        background-color: #0051d5;
    }
    
    .empty-state {
        text-align: center;
        padding: 100rpx 0;
        color: #999;
    }
    
    .empty-text {
        font-size: 32rpx;
    }
</style>
