<template>
	<view class="container">
		<!-- 返回按钮 -->
		<view class="header-bar">
			<uni-icons type="back" size="28" @click="goBack"></uni-icons>
		</view>
		
		<uni-card :is-shadow="false" is-full>
			<text class="uni-h6">音频数据采集 - 方言标注任务</text>
			<text class="uni-p">请用指定方言朗读以下内容</text>
		</uni-card>

		<uni-section title="待朗读文本" type="line">
			<view class="text-content">
				<view class="text-item" v-for="(text, index) in textList" :key="index">
					<view class="text-number">{{ index + 1 }}.</view>
					<view class="text-body">{{ text }}</view>
				</view>
			</view>
		</uni-section>

		<uni-section title="录音区域" type="line">
			<view class="audio-record-area">
				<view class="record-buttons">
					<button class="record-btn" @click="startRecord" :disabled="isRecording">开始录音</button>
					<button class="stop-btn" @click="stopRecord" :disabled="!isRecording">停止录音</button>
				</view>
				
				<view class="audio-preview" v-if="recordedFiles.length > 0">
					<text class="preview-title">已录制音频</text>
					<view class="audio-list">
						<view class="audio-item" v-for="(file, index) in recordedFiles" :key="index">
							<text class="audio-name">第{{ index + 1 }}段</text>
							<view class="audio-controls">
								<button class="play-btn" @click="playAudio(index)">{{ playingIndex === index ? '暂停' : '播放' }}</button>
							</view>
							<button class="delete-btn" @click="deleteAudio(index)">删除</button>
						</view>
					</view>
				</view>
			</view>
		</uni-section>

		<view class="submit-area">
			<button class="submit-btn" @click="submitTask" :disabled="recordedFiles.length === 0">提交任务</button>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			textList: [
				"您好，欢迎使用我们的服务，请问有什么可以帮助您的？",
				"今天天气真好，适合出去走走。",
				"请问您需要办理什么业务？"
			],
			isRecording: false,
			recordedFiles: [],
			tempFilePath: '',
			playingIndex: -1,
			audioContext: null
		};
	},
	methods: {
		startRecord() {
			const _this = this;
			_this.isRecording = true;
			
			// 开始录音
			uni.startRecord({
				success: function() {
					console.log('开始录音成功');
				},
				fail: function(err) {
					console.log('开始录音失败', err);
					_this.isRecording = false;
					uni.showToast({
						title: '录音失败',
						icon: 'none'
					});
				}
			});
		},
		stopRecord() {
			const _this = this;
			_this.isRecording = false;
			
			uni.stopRecord({
				success: function(res) {
					_this.tempFilePath = res.tempFilePath;
					_this.recordedFiles.push(_this.tempFilePath);
					console.log('录音文件路径:', _this.tempFilePath);
					uni.showToast({
						title: '录音成功',
						icon: 'success'
					});
				},
				fail: function(err) {
					console.log('停止录音失败', err);
					uni.showToast({
						title: '录音失败',
						icon: 'none'
					});
				}
			});
		},
		deleteAudio(index) {
			// 如果正在播放要删除的音频，先停止播放
			if (this.playingIndex === index) {
				this.stopAudio();
			}
			this.recordedFiles.splice(index, 1);
		},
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
			this.audioContext.src = this.recordedFiles[index];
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
		submitTask() {
			if (this.recordedFiles.length === 0) {
				uni.showToast({
					title: '请先录制音频',
					icon: 'none'
				});
				return;
			}
			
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
				
				// 清空录音文件
				this.recordedFiles = [];
			}, 1000);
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

.text-content {
	padding: 20rpx;
	background-color: #f5f5f5;
	border-radius: 10rpx;
}

.text-item {
	display: flex;
	margin-bottom: 20rpx;
	background-color: #fff;
	padding: 20rpx;
	border-radius: 10rpx;
}

.text-number {
	margin-right: 10rpx;
	font-weight: bold;
	color: #007aff;
}

.text-body {
	flex: 1;
	font-size: 28rpx;
	color: #333;
	line-height: 44rpx;
}

.audio-record-area {
	padding: 20rpx;
}

.record-buttons {
	display: flex;
	justify-content: space-around;
	margin-bottom: 30rpx;
}

.record-btn {
	background-color: #007aff;
	color: #fff;
}

.stop-btn {
	background-color: #ff3b30;
	color: #fff;
}

.audio-preview {
	padding: 20rpx;
	background-color: #f5f5f5;
	border-radius: 10rpx;
}

.preview-title {
	font-size: 28rpx;
	font-weight: bold;
	margin-bottom: 20rpx;
	color: #333;
}

.audio-item {
	background-color: #fff;
	padding: 20rpx;
	margin-bottom: 15rpx;
	border-radius: 10rpx;
}

.audio-name {
		font-size: 24rpx;
		color: #666;
		margin-bottom: 10rpx;
	}
	
	.audio-controls {
		margin: 10rpx 0;
	}
	
	.play-btn {
		background-color: #007aff;
		color: #fff;
		width: 100%;
	}

	.delete-btn {
	background-color: #f5f5f5;
	color: #ff3b30;
	margin-top: 10rpx;
}

.submit-area {
	padding: 20rpx;
}

.submit-btn {
	background-color: #007aff;
	color: #fff;
}
</style>