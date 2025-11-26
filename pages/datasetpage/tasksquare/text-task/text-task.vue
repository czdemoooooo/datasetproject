<template>
	<view class="container">
		<!-- 返回按钮 -->
		<view class="header-bar">
			<uni-icons type="back" size="28" @click="goBack"></uni-icons>
		</view>
		
		<uni-card :is-shadow="false" is-full>
			<text class="uni-h6">音频数据标注</text>
			<text class="uni-p">请为以下音频内容添加正确的文本标注</text>
		</uni-card>

		<uni-section title="标注任务列表" type="line">
			<view class="annotation-list">
				<view 
					class="annotation-item"
					v-for="(item, index) in annotationItems"
					:key="index"
					:class="{ active: currentIndex === index }"
					@click="selectItem(index)"
				>
					<view class="item-header">
						<view class="item-number">{{ index + 1 }}</view>
						<view class="item-status" :class="{ completed: item.isCompleted }">
							{{ item.isCompleted ? '已完成' : '未完成' }}
						</view>
					</view>
					<view class="item-content">
							<!-- 音频播放按钮 -->
							<button class="play-btn" @click="playAudio(index)">{{ playingIndex === index ? '暂停' : '播放' }}</button>
						</view>
				</view>
			</view>
		</uni-section>

		<uni-section title="当前标注" type="line" v-if="currentIndex >= 0">
			<view class="current-annotation">
				<!-- 语言选择 -->
				<view class="language-selector">
					<text class="selector-label">选择语言：</text>
					<radio-group v-model="annotationItems[currentIndex].language">
						<label><radio value="chinese" /> 中文</label>
						<label><radio value="english" /> 英文</label>
					</radio-group>
				</view>

				<!-- 标注输入框 -->
				<view class="annotation-textarea">
					<text class="textarea-label">标注内容：</text>
					<textarea 
						v-model="annotationItems[currentIndex].transcript"
						placeholder="请输入听到的内容"
						@input="onInputChange"
					></textarea>
				</view>

				<!-- 确认按钮 -->
				<button class="confirm-btn" @click="confirmAnnotation">确认标注</button>
			</view>
		</uni-section>

		<view class="progress-area">
			<view class="progress-info">
				<text>{{ completedCount }}/{{ annotationItems.length }} 已完成</text>
			</view>
			<uni-progress :percent="progressPercent" stroke-width="20" activeColor="#007aff" />
		</view>

		<view class="submit-area">
			<button class="submit-btn" @click="submitAllAnnotations" :disabled="completedCount < annotationItems.length">
				提交全部标注
			</button>
		</view>
	</view>
</template>

<script>
export default {
	data() {
			return {
				currentIndex: -1,
				playingIndex: -1,
				audioContext: null,
				annotationItems: [
				{
					audioUrl: '/static/audio/sample1.mp3', // 实际应用中替换为真实音频URL
					transcript: '',
					language: 'chinese',
					isCompleted: false
				},
				{
					audioUrl: '/static/audio/sample2.mp3',
					transcript: '',
					language: 'english',
					isCompleted: false
				},
				{
					audioUrl: '/static/audio/sample3.mp3',
					transcript: '',
					language: 'chinese',
					isCompleted: false
				}
			]
		};
	},
	computed: {
		completedCount() {
			return this.annotationItems.filter(item => item.isCompleted).length;
		},
		progressPercent() {
			if (this.annotationItems.length === 0) return 0;
			return Math.round((this.completedCount / this.annotationItems.length) * 100);
		}
	},
	methods: {
		// 选择标注项
		selectItem(index) {
			this.currentIndex = index;
		},
		// 监听输入变化
		onInputChange() {
			// 当有输入时自动保存草稿
			// 在实际应用中可以添加防抖逻辑
		},
		// 确认标注
		confirmAnnotation() {
			if (this.currentIndex < 0) return;

			const currentItem = this.annotationItems[this.currentIndex];
			if (!currentItem.transcript.trim()) {
				uni.showToast({
					title: '请输入标注内容',
					icon: 'none'
				});
				return;
			}

			// 标记为已完成
			this.$set(currentItem, 'isCompleted', true);

			// 提示用户
			uni.showToast({
				title: '标注已保存',
				icon: 'success'
			});

			// 自动选择下一个未完成的项目
			this.selectNextItem();
		},
		// 选择下一个未完成的项目
		selectNextItem() {
			const nextIndex = this.annotationItems.findIndex((item, index) => 
				index > this.currentIndex && !item.isCompleted
			);

			if (nextIndex >= 0) {
				this.currentIndex = nextIndex;
			}
		},
		// 播放音频
		playAudio(index) {
			// 如果点击的是正在播放的音频，则停止播放
			if (this.playingIndex === index) {
				this.stopAudio();
				return;
			}

			// 先停止之前播放的音频
			this.stopAudio();

			// 创建新的音频上下文
			this.audioContext = uni.createInnerAudioContext();
			this.audioContext.src = this.annotationItems[index].audioUrl;
			this.playingIndex = index;

			// 播放完成时的回调
			this.audioContext.onEnded(() => {
				this.playingIndex = -1;
			});

			// 播放出错时的回调
			this.audioContext.onError((res) => {
				console.log('播放错误:', res);
				this.playingIndex = -1;
				uni.showToast({
					title: '播放失败',
					icon: 'none'
				});
			});

			// 开始播放
			this.audioContext.play();
		},
		// 停止音频
		stopAudio() {
			if (this.audioContext) {
				this.audioContext.stop();
				this.audioContext.destroy();
				this.audioContext = null;
			}
			this.playingIndex = -1;
		},
		// 返回上一页
		goBack() {
			uni.navigateBack();
		},
		
		// 提交全部标注
		submitAllAnnotations() {
			// 检查是否所有项目都已完成
			const allCompleted = this.annotationItems.every(item => item.isCompleted);
			if (!allCompleted) {
				uni.showModal({
					title: '提示',
					content: '部分标注尚未完成，确定要提交吗？',
					confirmText: '确定',
					cancelText: '取消',
					success: (res) => {
						if (res.confirm) {
							this.doSubmit();
						}
					}
				});
				return;
			}

			// 全部完成，直接提交
			this.doSubmit();
		},
		// 执行提交
		doSubmit() {
			// 模拟提交
			uni.showLoading({
				title: '提交中...'
			});

			setTimeout(() => {
				uni.hideLoading();
				uni.showToast({
					title: '提交成功',
					icon: 'success'
				});

				// 重置数据
				this.annotationItems.forEach(item => {
					item.transcript = '';
					item.isCompleted = false;
				});
				this.currentIndex = -1;
			},
			1000);
		}
	}
};
</script>

<style scoped>
.container {
	padding: 20rpx;
}

.header-bar {
	padding: 20rpx;
	margin-bottom: 20rpx;
}

.header-bar uni-icons {
	color: #007aff;
}

.annotation-list {
	padding: 10rpx;
}

.annotation-item {
	margin-bottom: 20rpx;
	padding: 20rpx;
	background-color: #fff;
	border-radius: 10rpx;
	box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.1);
}

.annotation-item.active {
	border: 2rpx solid #007aff;
	box-shadow: 0 0 0 4rpx rgba(0, 122, 255, 0.1);
}

.item-header {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-bottom: 15rpx;
}

.item-number {
	font-size: 28rpx;
	font-weight: bold;
	color: #007aff;
}

.item-status {
	font-size: 24rpx;
	padding: 5rpx 15rpx;
	border-radius: 15rpx;
	background-color: #f5f5f5;
	color: #999;
}

.item-status.completed {
	background-color: #e8f4fd;
	color: #007aff;
}

.item-content {
		padding: 15rpx 0;
	}
	
	.play-btn {
		background-color: #007aff;
		color: #fff;
		width: 100%;
	}

.current-annotation {
	padding: 20rpx;
}

.language-selector {
	margin-bottom: 30rpx;
}

.selector-label {
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 15rpx;
}

radio-group {
	display: flex;
	gap: 40rpx;
}

radio-group label {
	font-size: 28rpx;
	color: #666;
}

.annotation-textarea {
	margin-bottom: 30rpx;
}

.textarea-label {
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 15rpx;
}

textarea {
	width: 100%;
	height: 200rpx;
	padding: 20rpx;
	background-color: #f5f5f5;
	border-radius: 10rpx;
	font-size: 28rpx;
}

.confirm-btn {
	background-color: #007aff;
	color: #fff;
	margin-bottom: 20rpx;
}

.progress-area {
	padding: 20rpx;
	background-color: #f5f5f5;
	border-radius: 10rpx;
	margin-bottom: 30rpx;
}

.progress-info {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-bottom: 10rpx;
	font-size: 26rpx;
	color: #666;
}

.submit-area {
	padding: 0 20rpx;
}

.submit-btn {
	background-color: #007aff;
	color: #fff;
}
</style>