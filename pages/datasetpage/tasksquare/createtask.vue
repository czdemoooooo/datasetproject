<template>
	<view class="create-task">
		<!-- 顶部按钮区域 -->
		<view class="top-buttons">
			<button class="task-btn" @click="showTasks('doing')">做任务</button>
			<button class="task-btn active" @click="showTasks('publishing')">发任务</button>
		</view>

		<!-- 任务发布表单 -->
		<view class="task-form">
			<!-- 任务类型 -->
			<view class="form-item">
				<view class="label">任务类型</view>
				<view class="input-group">
					<radio-group v-model="taskForm.taskType">
						<view class="radio-item">
							<radio value="text" />文字对话
						</view>
						<view class="radio-item">
							<radio value="audio" />音频录入
						</view>
						<view class="radio-item">
							<radio value="image" />图片拍摄
						</view>
						<view class="radio-item">
							<radio value="video" />视频拍摄
						</view>
					</radio-group>
				</view>
			</view>

			<!-- 任务名称 -->
			<view class="form-item">
				<view class="label">任务名称</view>
				<view class="input-group">
					<input 
						v-model="taskForm.taskName" 
						type="text" 
						placeholder="请输入任务名称" 
						class="input"
					/>
				</view>
			</view>

			<!-- 任务说明 -->
			<view class="form-item">
				<view class="label">任务说明</view>
				<view class="input-group">
					<textarea 
						v-model="taskForm.taskDescription" 
						placeholder="请详细描述任务要求" 
						class="textarea"
						rows="4"
					/>
				</view>
			</view>

			<!-- 数据总量要求 -->
			<view class="form-item">
				<view class="label">数据总量要求</view>
				<view class="input-group">
					<input 
						v-model="taskForm.dataQuantity" 
						type="number" 
						placeholder="请输入数据总量" 
						class="input"
					/>
					<text class="unit">条</text>
				</view>
			</view>

			<!-- 数据质量要求 -->
			<view class="form-item">
				<view class="label">数据质量要求</view>
				<view class="input-group">
					<textarea 
						v-model="taskForm.dataQuality" 
						placeholder="请详细描述数据质量要求" 
						class="textarea"
						rows="3"
					/>
				</view>
			</view>

			<!-- 要求交付日期 -->
			<view class="form-item">
				<view class="label">要求交付日期</view>
				<view class="input-group">
					<input 
						v-model="taskForm.deliveryDate" 
						type="date" 
						class="input"
					/>
				</view>
			</view>

			<!-- 费用信息 -->
			<view class="cost-info">
				<view class="cost-item">
					<text class="cost-label">数据成本预估：</text>
					<text class="cost-value">¥158000元</text>
				</view>
				<view class="cost-item">
					<text class="cost-label">预付定金（最少30%）：</text>
					<text class="cost-value">¥58000元</text>
				</view>
			</view>

			<!-- 支付按钮 -->
			<view class="payment-section">
				<view class="payment-verification">
					<checkbox-group v-model="taskForm.paymentVerify">
						<checkbox value="agree">我已阅读并同意《任务发布协议》</checkbox>
					</checkbox-group>
				</view>
				<button 
					class="pay-btn" 
					:disabled="!canPay" 
					@click="submitPayment"
				>
					立即支付
				</button>
			</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			taskForm: {
				taskType: 'text',
				taskName: '',
				taskDescription: '',
				dataQuantity: '',
				dataQuality: '',
				deliveryDate: '',
				paymentVerify: []
			}
		};
	},
	computed: {
		canPay() {
			// 检查是否同意协议以及所有必填项是否已填写
			return this.taskForm.paymentVerify.includes('agree') && 
				   this.taskForm.taskName.trim() !== '' &&
				   this.taskForm.taskDescription.trim() !== '' &&
				   this.taskForm.dataQuantity !== '' &&
				   this.taskForm.dataQuality.trim() !== '' &&
				   this.taskForm.deliveryDate !== '';
		}
	},
	methods: {
		showTasks(type) {
			if (type === 'doing') {
				// 返回到任务广场页面
				uni.navigateBack();
			}
		},
		submitPayment() {
			// 验证表单
			if (!this.validateForm()) {
				return;
			}

			// 模拟支付确认
			uni.showModal({
				title: '确认支付',
				content: '确认支付定金 ¥58000元？',
				showCancel: true,
				success: (res) => {
					if (res.confirm) {
						// 模拟支付成功
						this.simulatePayment();
					}
				}
			});
		},
		validateForm() {
			// 验证表单必填项
			if (!this.taskForm.taskName.trim()) {
				uni.showToast({
					title: '请输入任务名称',
					icon: 'none'
				});
				return false;
			}

			if (!this.taskForm.taskDescription.trim()) {
				uni.showToast({
					title: '请输入任务说明',
					icon: 'none'
				});
				return false;
			}

			if (!this.taskForm.dataQuantity) {
				uni.showToast({
					title: '请输入数据总量要求',
					icon: 'none'
				});
				return false;
			}

			if (!this.taskForm.dataQuality.trim()) {
				uni.showToast({
					title: '请输入数据质量要求',
					icon: 'none'
				});
				return false;
			}

			if (!this.taskForm.deliveryDate) {
				uni.showToast({
					title: '请选择交付日期',
					icon: 'none'
				});
				return false;
			}

			return true;
		},
		simulatePayment() {
				// 模拟支付过程
				uni.showLoading({
					title: '支付处理中...'
				});

				// 模拟网络延迟
				setTimeout(() => {
					uni.hideLoading();
					// 支付成功
					uni.showToast({
						title: '支付成功',
						icon: 'success'
					});

					// 延迟后返回任务广场
					setTimeout(() => {
						uni.navigateBack();
					}, 1500);
				}, 2000);
			}
		}
	};
</script>

<style scoped>
.create-task {
	padding: 20rpx;
	background-color: #f5f5f5;
}

.top-buttons {
	display: flex;
	justify-content: center;
	margin-bottom: 30rpx;
	padding: 20rpx 0;
	background-color: #fff;
	border-radius: 10rpx;
	box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.1);
}

.task-btn {
	width: 200rpx;
	margin: 0 20rpx;
	background-color: #f0f0f0;
	color: #333;
	border: none;
}

.task-btn.active {
	background-color: #007aff;
	color: #fff;
}

.task-form {
	background-color: #fff;
	border-radius: 10rpx;
	padding: 30rpx;
}

.form-item {
	margin-bottom: 30rpx;
}

.label {
	font-size: 28rpx;
	color: #333;
	margin-bottom: 15rpx;
	font-weight: 500;
}

.input-group {
	position: relative;
}

.input {
	width: 100%;
	height: 80rpx;
	border: 1rpx solid #ddd;
	border-radius: 8rpx;
	padding: 0 20rpx;
	font-size: 28rpx;
}

.textarea {
	width: 100%;
	border: 1rpx solid #ddd;
	border-radius: 8rpx;
	padding: 20rpx;
	font-size: 28rpx;
	min-height: 200rpx;
}

.unit {
	position: absolute;
	right: 20rpx;
	top: 50%;
	transform: translateY(-50%);
	color: #999;
	font-size: 28rpx;
}

.radio-group {
	display: flex;
	flex-wrap: wrap;
}

.radio-item {
	flex: 1;
	min-width: 150rpx;
	margin-bottom: 20rpx;
	display: flex;
	align-items: center;
}

.cost-info {
	background-color: #f5f5f5;
	padding: 20rpx;
	border-radius: 8rpx;
	margin: 30rpx 0;
}

.cost-item {
	display: flex;
	justify-content: space-between;
	margin-bottom: 15rpx;
}

.cost-item:last-child {
	margin-bottom: 0;
}

.cost-label {
	font-size: 28rpx;
	color: #666;
}

.cost-value {
	font-size: 32rpx;
	color: #ff6b6b;
	font-weight: 500;
}

.payment-section {
	margin-top: 40rpx;
}

.payment-verification {
	margin-bottom: 30rpx;
}

.pay-btn {
	width: 100%;
	height: 90rpx;
	background-color: #007aff;
	color: #fff;
	border: none;
	border-radius: 8rpx;
	font-size: 32rpx;
	font-weight: 500;
}

.pay-btn:disabled {
	background-color: #ccc;
	color: #fff;
}
</style>
