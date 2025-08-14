<template>
    <div class="bg-white  w-96  p-6 rounded-2xl shadow-lg ring-1 ring-slate-900/5">
        <h2 class="text-lg font-semibold mb-4 border-b border-slate-200 pb-3 text-slate-800">识别结果 ({{
            computedDetections.length }})</h2>
        
        <!-- 实时检测状态和处理时间 -->
        <div v-if="wsDetectionStore.isConnected" class="mb-3 text-sm text-slate-600">
            <div class="flex justify-between items-center">
                <span class="flex items-center">
                    <div class="w-2 h-2 bg-green-500 rounded-full animate-pulse mr-2"></div>
                    实时检测中
                </span>
                <span v-if="wsDetectionStore.processingTime">
                    处理时间: {{ wsDetectionStore.processingTime }}ms
                </span>
            </div>
        </div>
        
        <div class="h-48 overflow-y-auto pr-2">
            <div v-if="!computedDetections.length && detectionStore.status === 'idle'" class="text-center text-slate-500 pt-10">
                <p>等待检测指令...</p>
            </div>
            <div v-if="detectionStore.status === 'loading'" class="text-center text-slate-500 pt-10">
                <p>正在分析中，请稍候...</p>
            </div>
            <ul v-else-if="computedDetections.length" class="space-y-2">
                <li v-for="(item, index) in computedDetections" :key="index"
                    class="flex items-center justify-between p-3 rounded-lg transition-all duration-200 hover:bg-indigo-50 border-l-4 border-transparent hover:border-indigo-500">
                    <span class="font-medium text-slate-800">{{ item.class_name }}</span>
                    <span class="text-sm font-bold bg-green-100 text-green-800 px-2.5 py-1 rounded-full">{{
                        (item.confidence * 100).toFixed(1) }}%</span>
                </li>
            </ul>
        </div>
    </div>
</template>

<script setup lang="ts">
import { useDetectionStore, useWsDetectionStore } from '@/store';
import { computed } from 'vue';

const detectionStore = useDetectionStore();
const wsDetectionStore = useWsDetectionStore();

const computedDetections = computed(() => {
    // 优先显示实时检测结果
    if (wsDetectionStore.detections.length > 0) {
        return wsDetectionStore.detections;
    }
    // 否则显示图片检测结果
    return detectionStore.detectionResults?.detections || [];
});
</script>

<style scoped></style>