<template>
    <div>
        <h3 class="text-lg font-semibold mb-4 text-slate-800">摄像头控制</h3>

        <!-- 摄像头选择 -->
        <div class="mb-4">
            <label for="camera-select" class="block text-sm font-medium text-slate-700 mb-1">选择设备</label>
            <select id="camera-select" v-model="cameraStore.selectedCameraId"
                @change="cameraStore.switchCamera()"
                class="w-full px-3 py-2 bg-slate-50 border border-slate-300 rounded-md shadow-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500">
                <option v-if="cameraStore.availableCameras.length === 0" value="" disabled>
                    未找到可用摄像头
                </option>
                <option v-for="(cam, index) in cameraStore.availableCameras" :key="cam.deviceId" :value="cam.deviceId">
                    {{ cam.label || `Camera ${index + 1}` }}
                </option>
            </select>
        </div>

        <!-- 开关按钮 -->
        <button @click="cameraStore.toggleCamera()" :disabled="cameraStore.availableCameras.length === 0"
            :class="[
                'w-full font-bold py-2.5 px-4 rounded-lg shadow-md transition-all duration-300 transform hover:-translate-y-0.5 focus:outline-none focus:ring-2 focus:ring-offset-2',
                cameraStore.isCameraOn
                    ? 'bg-red-500 hover:bg-red-600 focus:ring-red-500'
                    : 'bg-green-500 hover:bg-green-600 focus:ring-green-500',
                'text-white disabled:bg-slate-400 disabled:transform-none disabled:cursor-not-allowed'
            ]">
            {{ cameraStore.isCameraOn ? '关闭摄像头' : '开启摄像头' }}
        </button>


    </div>
</template>

<script setup lang="ts">
import { useCameraStore } from '@/store';
import { onMounted } from 'vue';

const cameraStore = useCameraStore();

onMounted(() => {
    cameraStore.getCameraList();
});
</script>