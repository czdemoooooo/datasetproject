<template>
	<view class="task-square">
		<!-- 顶部按钮区域 -->
		<view class="top-buttons">
			<button class="task-btn active" @click="showTasks('doing')">做任务</button>
			<button class="task-btn" @click="showTasks('publishing')">发任务</button>
		</view>

		<!-- 任务列表区域 -->
		<view class="task-list">
			<view class="task-category" v-for="(category, idx) in taskCategories" :key="idx">
				<view class="category-title">{{ category.name }}</view>
				<view class="task-items">
					<view class="task-item" v-for="(task, taskIdx) in category.tasks" :key="taskIdx">
						<view class="task-info">
							<view class="task-title">{{ task.title }}</view>
							<view class="task-desc">{{ task.description }}</view>
						</view>
						<view class="task-actions">
							<button 
								class="start-btn" 
								:class="{ 'disabled': !task.active }"
								:disabled="!task.active"
								@click="startTask(task)"
							>
								{{ task.active ? '立即开始' : '任务结束' }}
							</button>
							<view class="participants">
								{{ task.active ? `已有 ${task.participants} 人参与` : '此任务已结束' }}
							</view>
						</view>
					</view>
				</view>
			</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			currentTab: 'doing',
			taskCategories: [
				{
					name: '文字对话任务',
					tasks: [
						{
							title: '客服对话训练数据采集',
							description: '根据给定场景进行模拟客服对话',
							active: true,
							participants: 1256,
							type: 'text'
						},
						{
							title: '多轮对话质量评估',
							description: '评估AI对话的连贯性和准确性',
							active: false,
							participants: 892,
							type: 'text'
						}
					]
				},
				{
					name: '音频录入任务',
					tasks: [
						{
							title: '普通话朗读数据集',
							description: '朗读给定文本，确保清晰标准',
							active: true,
							participants: 3421,
							type: 'audio'
						},
						{
							title: '方言语音采集',
							description: '使用指定方言朗读文本',
							active: true,
							participants: 567,
							type: 'audio'
						}
					]
				},
				{
					name: '图片拍摄任务',
					tasks: [
						{
							title: '场景识别图像采集',
							description: '拍摄指定场景的清晰照片',
							active: true,
							participants: 2345,
							type: 'image'
						},
						{
							title: '物体识别数据集',
							description: '多角度拍摄指定物体',
							active: false,
							participants: 1789,
							type: 'image'
						}
					]
				},
				{
					name: '视频拍摄任务',
					tasks: [
						{
							title: '动作识别视频采集',
							description: '完成指定动作的短视频拍摄',
							active: true,
							participants: 987,
							type: 'video'
						},
						{
							title: '表情识别数据',
							description: '展示各种表情的短视频',
							active: true,
							participants: 1456,
							type: 'video'
						}
					]
				}
			]
		};
	},
	methods: {
			showTasks(type) {
				this.currentTab = type;
				if (type === 'publishing') {
					// 跳转到发任务页面
					uni.navigateTo({
						url: './createtask'
					});
				}
				// 这里可以根据type切换不同的任务列表
				// 目前只实现了做任务的功能
			},
		startTask(task) {
			if (!task.active) return;
			
			// 根据任务类型跳转到不同页面
			switch(task.type) {
				case 'text':
					uni.navigateTo({
						url: './text-task/text-task'
					});
					break;
				case 'audio':
					uni.navigateTo({
						url: './audio-task/audio-task'
					});
					break;
				case 'image':
					uni.navigateTo({
						url: './image-task/image-task'
					});
					break;
				case 'video':
					uni.navigateTo({
						url: './video-task/video-task'
					});
					break;
			}
		}
	}
};
</script>

<style scoped>
.task-square {
	padding: 20rpx;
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
	background-color: #f5f5f5;
	color: #333;
	font-size: 28rpx;
}

.task-btn.active {
	background-color: #007aff;
	color: #fff;
}

.task-list {
	background-color: #f5f5f5;
	border-radius: 10rpx;
	padding: 20rpx;
}

.task-category {
	margin-bottom: 30rpx;
}

.category-title {
	font-size: 32rpx;
	font-weight: bold;
	margin-bottom: 20rpx;
	color: #333;
	padding-left: 20rpx;
	border-left: 6rpx solid #007aff;
}

.task-items {
	background-color: #fff;
	border-radius: 10rpx;
	overflow: hidden;
}

.task-item {
	display: flex;
	justify-content: space-between;
	align-items: center;
	padding: 20rpx;
	border-bottom: 2rpx solid #f0f0f0;
}

.task-item:last-child {
	border-bottom: none;
}

.task-info {
	flex: 1;
	padding-right: 20rpx;
}

.task-title {
	font-size: 28rpx;
	font-weight: 500;
	color: #333;
	margin-bottom: 10rpx;
}

.task-desc {
	font-size: 24rpx;
	color: #666;
}

.task-actions {
	text-align: center;
}

.start-btn {
	width: 160rpx;
	height: 70rpx;
	line-height: 70rpx;
	padding: 0;
	background-color: #007aff;
	color: #fff;
	font-size: 26rpx;
	margin-bottom: 10rpx;
}

.start-btn.disabled {
	background-color: #ccc;
}

.participants {
	font-size: 22rpx;
	color: #999;
}
</style>
