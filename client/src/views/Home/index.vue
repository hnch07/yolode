<template>
  <div class="min-h-screen p-4 bg-slate-100 text-slate-800 font-sans">
    <!-- 标题栏 -->
    <Header />

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
      <!-- 左侧：模式选择与控制面板 -->
      <aside class="lg:col-span-1 flex flex-col gap-8">

        <!-- 模式选择 -->
        <TypeMode :typeModes="typeModes" :currentMode="currentMode" @setDetectionMode="setDetectionMode" />

        <!-- 通用参数设置 -->
        <div class="bg-white p-6 rounded-2xl shadow-lg ring-1 ring-slate-900/5">
          <h2 class="text-lg font-semibold mb-4 border-b border-slate-200 pb-3 text-slate-800">检测参数</h2>
          <div class="space-y-5">
            <div>
              <label for="model-select" class="block text-sm font-medium text-slate-700 mb-1">选择模型</label>
              <select id="model-select" v-model="selectedModel"
                class="w-full px-3 py-2 bg-slate-50 border border-slate-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500">
                <option value="yolov8n">YOLOv8n (轻量)</option>
                <option value="yolov8s">YOLOv8s (标准)</option>
              </select>
            </div>
            <div>
              <label for="confidence-slider" class="flex justify-between text-sm font-medium text-slate-700 mb-1">
                <span>置信度阈值</span>
                <span class="font-bold text-indigo-600">{{ confidenceThreshold }}</span>
              </label>
              <input id="confidence-slider" type="range" min="0" max="1" step="0.05" v-model="confidenceThreshold"
                class="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer range-thumb">
            </div>
            <button @click="runDetection" :disabled="isButtonDisabled"
              class="w-full bg-gradient-to-r from-blue-500 to-indigo-600 text-white font-bold py-3 px-4 rounded-lg shadow-lg transition-all duration-300 transform hover:-translate-y-0.5 hover:shadow-xl focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:bg-gradient-to-r disabled:from-slate-400 disabled:to-slate-400 disabled:shadow-none disabled:transform-none disabled:cursor-not-allowed">
              {{ detectionButtonText }}
            </button>
          </div>
        </div>
      </aside>

      <!-- 右侧：图像/视频显示和结果 -->
      <section class="lg:col-span-2 flex flex-col gap-8">
        <!-- 显示区 -->
        <div class="bg-white p-6 rounded-2xl shadow-lg ring-1 ring-slate-900/5 h-full">
          <h2 class="text-lg font-semibold mb-4 border-b border-slate-200 pb-3 text-slate-800">检测视窗</h2>
          <div
            class="relative w-full h-[500px] bg-slate-200 rounded-xl flex items-center justify-center overflow-hidden">
            <div
              v-if="(currentMode === 'image' && !detectionStore.sourceImageUrl) || (currentMode === 'realtime' && !cameraStore.isCameraOn)"
              class=" text-slate-500 flex flex-col items-center justify-center z-10">
              <img :src="currentMode === 'realtime' ? videompty : imgempty" alt="">
              <p class="mt-2 font-medium">{{ placeholderText }}</p>
            </div>
            <img v-if="currentMode === 'image' && detectionStore.sourceImageUrl" :src="detectionStore.sourceImageUrl"
              alt="Uploaded for detection" class="max-w-full max-h-full object-contain" />
            <video ref="videoRef" v-show="currentMode === 'realtime' && cameraStore.isCameraOn"
              class="w-full h-full object-cover" autoplay playsinline muted></video>
            <!-- Canvas 覆盖层 -->
            <!-- <canvas ref="canvasRef" class="absolute top-0 left-0 w-full h-full pointer-events-none"></canvas> -->
          </div>
        </div>

        <!-- 检测结果列表 -->
        <DetectionRes />
      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
import { imgempty, videompty } from '@/assets';
import { useCameraStore, useDetectionStore } from '@/store';
import { computed, onMounted, ref, watch } from 'vue';
import DetectionRes from './components/DetectionRes.vue';
import Header from './components/Header.vue';
import TypeMode from './components/TypeMode.vue';
const detectionStore = useDetectionStore();
const cameraStore = useCameraStore();
interface DetectionResult {
  class: string;
  confidence: number;
}

const isDetecting = ref<boolean>(false);
const selectedModel = ref<string>('yolov8n');
const confidenceThreshold = ref<number>(0.5);
const detections = ref<DetectionResult[]>([]);


const videoRef = ref<HTMLVideoElement | null>(null);

const typeModes = ref([
  { label: '图片检测', value: 'image' },
  { label: '实时检测', value: 'realtime' }
])
const currentMode = ref<string>('image');
const setDetectionMode = (mode: 'image' | 'realtime') => {
  if (currentMode.value === mode) return;
  currentMode.value = mode;
};

const isButtonDisabled = computed(() => {
  if (isDetecting.value) return true;
  if (currentMode.value === 'image' && !detectionStore.sourceImageUrl) return true;
  if (currentMode.value === 'realtime' && !cameraStore.isCameraOn) return true;
  return false;
});

const detectionButtonText = computed(() => {
  if (isDetecting.value) return "检测中...";
  return currentMode.value === 'image' ? '开始图片检测' : '开始实时检测';
});

const placeholderText = computed(() => {
  if (currentMode.value === 'image') return '请先在左侧上传图片';
  if (currentMode.value === 'realtime') return '请在左侧开启摄像头';
  return '';
});


const runDetection = () => {
  if (currentMode.value === 'image') runImageDetection();
  else runRealtimeDetection();
};

const runImageDetection = async () => {
  isDetecting.value = true;
  detections.value = [];
  await new Promise(r => setTimeout(r, 1500));
  detections.value = [
    { class: 'Person', confidence: 0.92 },
    { class: 'Car', confidence: 0.88 },
    { class: 'Dog', confidence: 0.95 },
    { class: 'Traffic Light', confidence: 0.76 },
  ];
  isDetecting.value = false;
};

const runRealtimeDetection = () => {
  isDetecting.value = !isDetecting.value;
  // TODO: Implement realtime detection loop logic here
};

onMounted(() => {
  if (videoRef.value) {
    // 将 video 元素实例传递给 store
    cameraStore.setVideoElement(videoRef.value);
  }
});

watch(() => cameraStore.stream, (stream) => {
  console.log(stream, 'sssssss');
  if (videoRef.value && stream) {
    videoRef.value.srcObject = stream;
  } else if (videoRef.value) {
    videoRef.value.srcObject = null;
  }
})
</script>

<style scoped>
/* 自定义 range input 滑块样式 */
.range-thumb::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 20px;
  height: 20px;
  background-color: #4f46e5;
  /* indigo-600 */
  border-radius: 50%;
  cursor: pointer;
  margin-top: -7px;
  /* 垂直居中滑块 */
  transition: background-color 0.2s;
}

.range-thumb::-moz-range-thumb {
  width: 20px;
  height: 20px;
  background-color: #4f46e5;
  border-radius: 50%;
  cursor: pointer;
}

.range-thumb:hover::-webkit-slider-thumb {
  background-color: #4338ca;
  /* indigo-700 */
}

/* 淡入动画 */
@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(10px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-fade-in {
  animation: fade-in 0.4s ease-in-out;
}
</style>