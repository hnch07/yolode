<template>
    <div class="bg-white p-6 rounded-2xl shadow-lg ring-1 ring-slate-900/5">

        <!-- 1. 模式切换  -->
        <div>
            <h2 class="text-xl font-bold mb-4 text-slate-900">检测模式</h2>
            <div class="flex bg-slate-200/60 rounded-lg p-1 space-x-1">
                <button v-for="item in typeModes" :key="item.value" @click="setDetectionMode(item.value)"
                    :class="['w-full py-2.5 px-4 rounded-md text-sm font-bold transition-all duration-300',
                        currentMode === item.value ? 'bg-white text-indigo-600 shadow-md' : 'text-slate-600 hover:bg-slate-300/60']">
                    {{ item.label }}
                </button>
            </div>
        </div>

        <!-- 分隔线  -->
        <div class="border-t border-slate-200 my-6"></div>
        <div class="h-52">
            <transition name="fade" mode="out-in">

                <!-- 图片检测控制 -->
                <ImageDetection v-if="currentMode === 'image'" key="image-panel" />

                <!-- 摄像头检测控制 -->
                <CameraDetection v-else-if="currentMode === 'realtime'" key="realtime-panel" />

                <!-- 监控检测控制 -->
                <div v-else-if="currentMode === 'wsStream'" key="wsStream-panel"
                    class="flex items-center justify-center h-full text-slate-500">
                    <!-- <p class="text-lg font-medium">监控检测模式正在开发中，敬请期待！</p> -->
                    <button @click="connectWsStream"
                        class="bg-blue-500 text-white font-bold py-2 px-4 rounded-lg shadow-lg transition-all duration-300 transform hover:-translate-y-0.5 hover:shadow-xl focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500">
                        {{ wsCameraStore.statusDisplay.text }}
                    </button>
                </div>
            </transition>
        </div>

    </div>
</template>

<!-- SCRIPT 和 STYLE 部分保持不变 -->
<script setup lang="ts">
import { useWsCameraStore } from '@/store';
import { ref } from 'vue';
import CameraDetection from './CameraDetection.vue';
import ImageDetection from './ImageDetection.vue';
interface Props {
    typeModes: {
        label: string;
        value: string;
    }[];
    currentMode: string;
}
const emits = defineEmits(['setDetectionMode']);
const wsCameraStore = useWsCameraStore();
const props = defineProps<Props>();

const isDetecting = ref<boolean>(false);
const imageUrl = ref<string | null>(null);
const setDetectionMode = (mode: string) => {
    emits('setDetectionMode', mode);
};
// const btnText = computed(() => {
//      wsCameraStore.status === 'connected' ? '断开连接' : '连接监控摄像头';
// });

const connectWsStream = () => {
    // 这里可以调用 WebSocket 连接的逻辑
    // console.log("连接监控摄像头...");
    if (wsCameraStore.status === 'connected') {
        wsCameraStore.disconnect();
        resetState();
        return;
    }
    wsCameraStore.connect()
}

const resetState = () => {
    isDetecting.value = false;
    imageUrl.value = null;
};

</script>

<style scoped>
/* 淡入淡出过渡效果 */
.fade-enter-active,
.fade-leave-active {
    transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
    opacity: 0;
}
</style>