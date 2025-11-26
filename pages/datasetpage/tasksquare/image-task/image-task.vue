<template>
	<view class="container">
		<!-- 返回按钮 -->
		<view class="header-bar">
			<uni-icons type="back" size="28" @click="goBack"></uni-icons>
		</view>
		
		<uni-card :is-shadow="false" is-full>
			<text class="uni-h6">图片数据采集</text>
			<text class="uni-p">拍摄指定场景照片并进行标注</text>
		</uni-card>

		<uni-section title="拍摄任务要求" type="line">
			<view class="task-requirements">
				<view class="requirement-item" v-for="(req, index) in shootingRequirements" :key="index">
					<view class="requirement-number">{{ index + 1 }}.</view>
					<view class="requirement-content">{{ req }}</view>
				</view>
			</view>
		</uni-section>

		<uni-section title="拍摄照片" type="line">
			<view class="image-upload-area">
				<uni-file-picker
					v-model="imageValue"
					mode="grid"
					:limit="9"
					:del-icon="true"
					:image-styles="imageStyles"
					:source-type="['camera', 'album']"
					fileMediatype="image"
					placeholder="点击拍摄或选择照片"
					@success="uploadImage"
				/>
			</view>
		</uni-section>

		<uni-section title="图片标注" type="line" v-if="selectedImageIndex >= 0">
			<view class="annotation-area">
				<!-- 预览选中的图片 -->
				<view class="image-preview">
					<image :src="imageValue[selectedImageIndex].url" mode="aspectFit"></image>
				</view>

				<!-- 标注工具选择 -->
				<view class="annotation-tools">
					<text class="tool-title">选择标注工具：</text>
					<view class="tools-list">
						<view 
							class="tool-item" 
							v-for="tool in annotationTools" 
							:key="tool.value"
							:class="{ active: selectedTool === tool.value }"
							@click="selectTool(tool.value)"
						>
							{{ tool.label }}
						</view>
					</view>
				</view>

				<!-- 标注说明输入 -->
				<view class="annotation-input">
					<text class="input-label">标注说明：</text>
					<textarea 
						v-model="currentAnnotation.text" 
						placeholder="请输入标注说明"
						:value="getAnnotationText(selectedImageIndex)"
						@input="updateAnnotation($event, selectedImageIndex)"
					></textarea>
				</view>

				<!-- 保存标注按钮 -->
				<button class="save-annotation-btn" @click="saveAnnotation">保存标注</button>
			</view>
		</uni-section>

		<view class="submit-area">
			<button class="submit-btn" @click="submitTask" :disabled="imageValue.length === 0">提交任务</button>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			// 拍摄任务要求
			shootingRequirements: [
				"拍摄道路场景，清晰可见路面情况",
				"拍摄车辆照片，确保车辆特征可辨识",
				"拍摄动物照片，注意动物姿态和环境"
			],
			// 图片上传相关
			imageValue: [],
			imageStyles: {
				width: 200,
				height: 200,
				borderRadius: 8
			},
			// 标注相关
			selectedImageIndex: -1,
			annotationTools: [
				{ label: '矩形框', value: 'rect' },
				{ label: '圆形', value: 'circle' },
				{ label: '线段', value: 'line' },
				{ label: '文字', value: 'text' }
			],
			selectedTool: 'rect',
			// 存储每张图片的标注信息
			imageAnnotations: [],
			currentAnnotation: {
				text: ''
			}
		};
	},
	methods: {
		// 上传图片成功回调
		uploadImage(e) {
			console.log('上传图片成功', e);
			// 为新上传的图片初始化标注信息
			this.imageValue.forEach((item, index) => {
				if (!this.imageAnnotations[index]) {
					this.$set(this.imageAnnotations, index, {
						text: '',
						tool: 'rect'
					});
				}
			});
		},
		// 选择标注的图片
		selectImage(index) {
			this.selectedImageIndex = index;
			this.selectedTool = this.imageAnnotations[index]?.tool || 'rect';
			this.currentAnnotation.text = this.imageAnnotations[index]?.text || '';
		},
		// 选择标注工具
		selectTool(tool) {
			this.selectedTool = tool;
			if (this.selectedImageIndex >= 0) {
				this.$set(this.imageAnnotations[this.selectedImageIndex], 'tool', tool);
			}
		},
		// 获取指定图片的标注文本
		getAnnotationText(index) {
			return this.imageAnnotations[index]?.text || '';
		},
		// 更新标注文本
		updateAnnotation(event, index) {
			if (!this.imageAnnotations[index]) {
				this.$set(this.imageAnnotations, index, {
					text: event.target.value,
					tool: this.selectedTool
				});
			} else {
				this.$set(this.imageAnnotations[index], 'text', event.target.value);
			}
		},
		// 保存标注
		saveAnnotation() {
			if (this.selectedImageIndex >= 0) {
				this.$set(this.imageAnnotations[this.selectedImageIndex], 'text', this.currentAnnotation.text);
				this.$set(this.imageAnnotations[this.selectedImageIndex], 'tool', this.selectedTool);
				uni.showToast({
					title: '标注保存成功',
					icon: 'success'
				});
			}
		},
		// 提交任务
		submitTask() {
			if (this.imageValue.length === 0) {
				uni.showToast({
					title: '请先上传图片',
					icon: 'none'
				});
				return;
			}

			// 检查是否所有图片都已标注
			const unannotatedImages = this.imageValue.filter((item, index) => {
				return !this.imageAnnotations[index] || !this.imageAnnotations[index].text;
			});

			if (unannotatedImages.length > 0) {
				uni.showModal({
					title: '提示',
					content: '部分图片尚未标注，确定要提交吗？',
					confirmText: '确定',
					cancelText: '取消',
					success: (res) => {
						if (res.confirm) {
							this.doSubmit();
						}
					}
				});
			} else {
				this.doSubmit();
			}
		},
		// 返回上一页
		goBack() {
			uni.navigateBack();
		},
		// 执行提交操作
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

				// 清空数据
				this.imageValue = [];
				this.imageAnnotations = [];
				this.selectedImageIndex = -1;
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

.task-requirements {
	padding: 20rpx;
	background-color: #f5f5f5;
	border-radius: 10rpx;
}

.requirement-item {
	display: flex;
	margin-bottom: 20rpx;
	background-color: #fff;
	padding: 20rpx;
	border-radius: 10rpx;
}

.requirement-number {
	margin-right: 10rpx;
	font-weight: bold;
	color: #007aff;
}

.requirement-content {
	flex: 1;
	font-size: 28rpx;
	color: #333;
	line-height: 44rpx;
}

.image-upload-area {
	padding: 20rpx;
}

.annotation-area {
	padding: 20rpx;
}

.image-preview {
	margin-bottom: 30rpx;
	text-align: center;
}

.image-preview image {
	max-width: 100%;
	max-height: 400rpx;
	border-radius: 10rpx;
}

.annotation-tools {
	margin-bottom: 30rpx;
}

.tool-title {
	display: block;
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
	margin-bottom: 15rpx;
}

.tools-list {
	display: flex;
	flex-wrap: wrap;
}

.tool-item {
	padding: 10rpx 20rpx;
	margin-right: 20rpx;
	margin-bottom: 15rpx;
	background-color: #f5f5f5;
	border-radius: 20rpx;
	font-size: 26rpx;
	color: #666;
}

.tool-item.active {
	background-color: #007aff;
	color: #fff;
}

.annotation-input {
	margin-bottom: 30rpx;
}

.input-label {
	display: block;
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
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

.save-annotation-btn {
	background-color: #007aff;
	color: #fff;
	margin-bottom: 30rpx;
}

.submit-area {
	padding: 20rpx;
}

.submit-btn {
	background-color: #007aff;
	color: #fff;
}
</style>