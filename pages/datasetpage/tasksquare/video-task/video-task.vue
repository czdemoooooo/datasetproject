<template>
	<view class="container">
		<!-- 返回按钮 -->
		<view class="header-bar">
			<uni-icons type="back" size="28" @click="goBack"></uni-icons>
		</view>
		
		<uni-card :is-shadow="false" is-full>
			<text class="uni-h6">图片数据标注</text>
			<text class="uni-p">为图片添加标注，选择标注工具并输入说明</text>
		</uni-card>

		<uni-section title="标注任务列表" type="line">
			<view class="image-list">
				<view 
					class="image-item"
					v-for="(item, index) in annotationItems"
					:key="index"
					:class="{ active: currentIndex === index }"
					@click="selectImage(index)"
				>
					<image :src="item.imageUrl" mode="aspectFit"></image>
					<view class="image-overlay">
						<view class="item-number">{{ index + 1 }}</view>
						<view class="item-status" :class="{ completed: item.isCompleted }">
							{{ item.isCompleted ? '已完成' : '未完成' }}
						</view>
					</view>
				</view>
			</view>
		</uni-section>

		<uni-section title="图片标注工具" type="line" v-if="currentIndex >= 0">
			<view class="annotation-tools">
				<text class="tools-title">选择标注工具：</text>
				<view class="tools-grid">
					<view 
						class="tool-item"
						v-for="tool in annotationTools"
						:key="tool.value"
						:class="{ active: annotationItems[currentIndex].selectedTool === tool.value }"
						@click="selectTool(tool.value)"
					>
						<text class="tool-icon">{{ tool.icon }}</text>
						<text class="tool-name">{{ tool.label }}</text>
					</view>
				</view>
			</view>
		</uni-section>

		<uni-section title="标注对象类别" type="line" v-if="currentIndex >= 0">
			<view class="category-selector">
				<text class="category-title">选择对象类别：</text>
				<scroll-view class="category-scroll" scroll-x>
					<view 
						class="category-item"
						v-for="category in objectCategories"
						:key="category.value"
						:class="{ active: annotationItems[currentIndex].selectedCategory === category.value }"
						@click="selectCategory(category.value)"
					>
						{{ category.label }}
					</view>
				</scroll-view>
			</view>
		</uni-section>

		<uni-section title="图片预览与标注" type="line" v-if="currentIndex >= 0">
			<view class="image-annotation-area">
				<!-- 图片预览区域 -->
				<view class="image-preview">
					<image 
						:src="annotationItems[currentIndex].imageUrl" 
						mode="aspectFit"
						@click="addAnnotationPoint"
					></image>
					<!-- 这里可以根据需要添加实际的标注绘制逻辑 -->
				</view>

				<!-- 标注列表 -->
				<view class="annotations-list" v-if="annotationItems[currentIndex].annotations.length > 0">
					<text class="annotations-title">当前标注：</text>
					<view 
						class="annotation-entry"
						v-for="(annotation, idx) in annotationItems[currentIndex].annotations"
						:key="idx"
					>
						<view class="annotation-header">
							<text class="annotation-category">{{ getCategoryLabel(annotation.category) }}</text>
							<button class="delete-annotation-btn" @click="deleteAnnotation(idx)">删除</button>
						</view>
						<textarea 
							v-model="annotation.description"
							placeholder="请输入标注说明"
							@input="updateAnnotationDescription(idx, $event)"
						></textarea>
					</view>
				</view>

				<!-- 添加标注按钮 -->
				<button class="add-annotation-btn" @click="addNewAnnotation">添加新标注</button>
			</view>
		</uni-section>

		<view class="progress-area">
			<view class="progress-info">
				<text>{{ completedCount }}/{{ annotationItems.length }} 已完成</text>
			</view>
			<uni-progress :percent="progressPercent" stroke-width="20" activeColor="#007aff" />
		</view>

		<view class="action-buttons">
			<button class="complete-btn" @click="markAsCompleted" :disabled="currentIndex < 0">
				标记当前图片为已完成
			</button>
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
			// 标注工具列表
			annotationTools: [
				{ label: '矩形框', value: 'rect', icon: '□' },
				{ label: '圆形', value: 'circle', icon: '○' },
				{ label: '线段', value: 'line', icon: '—' },
				{ label: '点', value: 'point', icon: '●' },
				{ label: '多边形', value: 'polygon', icon: '△' }
			],
			// 对象类别
			objectCategories: [
				{ label: '人', value: 'person' },
				{ label: '车辆', value: 'vehicle' },
				{ label: '道路', value: 'road' },
				{ label: '动物', value: 'animal' },
				{ label: '植物', value: 'plant' },
				{ label: '建筑', value: 'building' },
				{ label: '其他', value: 'other' }
			],
			// 标注任务列表
			annotationItems: [
				{
					imageUrl: '/static/images/sample1.jpg', // 实际应用中替换为真实图片URL
					selectedTool: 'rect',
					selectedCategory: 'person',
					annotations: [],
					isCompleted: false
				},
				{
					imageUrl: '/static/images/sample2.jpg',
					selectedTool: 'rect',
					selectedCategory: 'vehicle',
					annotations: [],
					isCompleted: false
				},
				{
					imageUrl: '/static/images/sample3.jpg',
					selectedTool: 'rect',
					selectedCategory: 'road',
					annotations: [],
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
		// 选择图片
		selectImage(index) {
			this.currentIndex = index;
		},
		// 选择标注工具
		selectTool(tool) {
			if (this.currentIndex < 0) return;
			this.$set(this.annotationItems[this.currentIndex], 'selectedTool', tool);
		},
		// 选择对象类别
		selectCategory(category) {
			if (this.currentIndex < 0) return;
			this.$set(this.annotationItems[this.currentIndex], 'selectedCategory', category);
		},
		// 获取类别标签
		getCategoryLabel(value) {
			const category = this.objectCategories.find(cat => cat.value === value);
			return category ? category.label : '未知';
		},
		// 添加标注点
		addAnnotationPoint(e) {
			// 在实际应用中，这里可以实现点击图片添加标注点的逻辑
			console.log('添加标注点', e);
		},
		// 添加新标注
		addNewAnnotation() {
			if (this.currentIndex < 0) return;

			const currentItem = this.annotationItems[this.currentIndex];
			currentItem.annotations.push({
				tool: currentItem.selectedTool,
				category: currentItem.selectedCategory,
				description: '',
				// 实际应用中这里会包含坐标信息等
				coordinates: []
			});
		},
		// 更新标注描述
		updateAnnotationDescription(index, event) {
			if (this.currentIndex < 0) return;
			this.annotationItems[this.currentIndex].annotations[index].description = event.target.value;
		},
		// 删除标注
		deleteAnnotation(index) {
			if (this.currentIndex < 0) return;
			this.annotationItems[this.currentIndex].annotations.splice(index, 1);
		},
		// 标记为已完成
		markAsCompleted() {
			if (this.currentIndex < 0) return;

			const currentItem = this.annotationItems[this.currentIndex];
			if (currentItem.annotations.length === 0) {
				uni.showModal({
					title: '提示',
					content: '当前图片尚未添加任何标注，确定要标记为已完成吗？',
					confirmText: '确定',
					cancelText: '取消',
					success: (res) => {
						if (res.confirm) {
							this.$set(currentItem, 'isCompleted', true);
							uni.showToast({
								title: '已标记为完成',
								icon: 'success'
							});
						}
					}
				});
			} else {
				this.$set(currentItem, 'isCompleted', true);
				uni.showToast({
					title: '已标记为完成',
					icon: 'success'
				});
			}
		},
		// 提交全部标注
		submitAllAnnotations() {
			// 检查是否所有项目都已完成
			const allCompleted = this.annotationItems.every(item => item.isCompleted);
			if (!allCompleted) {
				uni.showModal({
					title: '提示',
					content: '部分图片尚未完成标注，确定要提交吗？',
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
		// 返回上一页
		goBack() {
			uni.navigateBack();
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
					item.annotations = [];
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

.image-list {
	padding: 10rpx;
	display: flex;
	flex-wrap: wrap;
	gap: 20rpx;
}

.image-item {
	width: 220rpx;
	height: 220rpx;
	position: relative;
	border-radius: 10rpx;
	overflow: hidden;
	box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.1);
}

.image-item.active {
	border: 3rpx solid #007aff;
	box-shadow: 0 0 0 5rpx rgba(0, 122, 255, 0.1);
}

.image-item image {
	width: 100%;
	height: 100%;
}

.image-overlay {
	position: absolute;
	bottom: 0;
	left: 0;
	right: 0;
	background-color: rgba(0, 0, 0, 0.6);
	color: #fff;
	padding: 10rpx;
	font-size: 20rpx;
	display: flex;
	justify-content: space-between;
	align-items: center;
}

.item-number {
	font-weight: bold;
}

.item-status {
	padding: 3rpx 10rpx;
	border-radius: 10rpx;
	background-color: rgba(255, 255, 255, 0.3);
	font-size: 18rpx;
}

.item-status.completed {
	background-color: rgba(46, 204, 113, 0.8);
}

.annotation-tools {
	padding: 20rpx;
}

.tools-title {
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 20rpx;
}

.tools-grid {
	display: flex;
	flex-wrap: wrap;
	gap: 20rpx;
}

.tool-item {
	width: 120rpx;
	height: 120rpx;
	display: flex;
	flex-direction: column;
	align-items: center;
	justify-content: center;
	background-color: #f5f5f5;
	border-radius: 10rpx;
	font-size: 24rpx;
	color: #666;
}

.tool-item.active {
	background-color: #007aff;
	color: #fff;
}

.tool-icon {
	font-size: 36rpx;
	margin-bottom: 10rpx;
}

.category-selector {
	padding: 20rpx;
}

.category-title {
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 20rpx;
}

.category-scroll {
	white-space: nowrap;
}

.category-item {
	display: inline-block;
	padding: 10rpx 20rpx;
	margin-right: 20rpx;
	background-color: #f5f5f5;
	border-radius: 20rpx;
	font-size: 26rpx;
	color: #666;
}

.category-item.active {
	background-color: #007aff;
	color: #fff;
}

.image-annotation-area {
	padding: 20rpx;
}

.image-preview {
	margin-bottom: 30rpx;
	text-align: center;
	background-color: #f5f5f5;
	border-radius: 10rpx;
	padding: 20rpx;
}

.image-preview image {
	max-width: 100%;
	max-height: 400rpx;
}

.annotations-list {
	margin-bottom: 30rpx;
}

.annotations-title {
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 20rpx;
}

.annotation-entry {
	margin-bottom: 20rpx;
	padding: 20rpx;
	background-color: #fff;
	border-radius: 10rpx;
	box-shadow: 0 2rpx 10rpx rgba(0, 0, 0, 0.1);
}

.annotation-header {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-bottom: 15rpx;
}

.annotation-category {
	font-size: 26rpx;
	font-weight: bold;
	color: #007aff;
}

.delete-annotation-btn {
	background-color: #f5f5f5;
	color: #ff3b30;
	font-size: 24rpx;
	padding: 5rpx 15rpx;
}

.annotation-entry textarea {
	width: 100%;
	height: 150rpx;
	padding: 15rpx;
	background-color: #f5f5f5;
	border-radius: 10rpx;
	font-size: 26rpx;
}

.add-annotation-btn {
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

.action-buttons {
	padding: 0 20rpx;
}

.complete-btn {
	background-color: #34c759;
	color: #fff;
	margin-bottom: 20rpx;
}

.submit-btn {
	background-color: #007aff;
	color: #fff;
}
</style>