<template>
    <div class="bg-white p-6 rounded-2xl shadow-lg ring-1 ring-slate-900/5" >
        <h2 class="text-lg font-semibold mb-4 border-b border-slate-200 pb-3 text-slate-800">识别结果 ({{
            computedDetections.length }})</h2>
        <div class="h-48 overflow-y-auto pr-2">
            <div v-if="computedDetections.length && detectionStore.status === 'idle'" class="text-center text-slate-500 pt-10">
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
                        (item.confidence
                            * 100).toFixed(1) }}%</span>
                </li>
            </ul>
        </div>
    </div>
</template>

<script setup lang="ts">
import { useDetectionStore } from '@/store';
import { computed } from 'vue';
const detectionStore = useDetectionStore();
const computedDetections = computed(() => {
    return detectionStore.detectionResults?.detections || []
});
</script>

<style scoped></style>