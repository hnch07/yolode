<template>
    <div>
        <h3 class="text-lg font-semibold mb-4 text-slate-800">上传图片</h3>
        <DragUpload @files-selected="handleFilesUpload">
            <div class="flex flex-col items-center justify-center">
                <img :src="upload" alt="">
                <p class="mt-2 text-sm text-slate-600">拖拽文件或 <span class="font-semibold text-indigo-600">点击上传</span>
                </p>
                <p class="text-xs text-slate-500 mt-1">支持 PNG, JPG, WEBP 等格式</p>
            </div>
        </DragUpload>
    </div>
</template>

<script setup lang="ts">
import { upload } from '@/assets';
import DragUpload from '@/components/DragUpload.vue';
import { useDetectionStore } from '@/store';
const detectionStore = useDetectionStore()
const handleFilesUpload = async (e: any) => {
    const files = e;
    if (files.length === 0) {
        return;
    }
    const fileUrl = URL.createObjectURL(files[0]);
    detectionStore.setSourceImageUrl(fileUrl);
    const formData = new FormData();
    files.forEach((file: File) => {
        formData.append('file', file);
    });
    try {
        await detectionStore.detectImage(formData)
    } catch (detectionStore) {
        console.error('检测失败:', detectionStore);
    }
}
</script>

<style scoped></style>