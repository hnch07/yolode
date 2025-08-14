<template>
    <div
        class="border-2 border-dashed border-slate-300 rounded-xl p-8 text-center cursor-pointer transition-colors duration-300 hover:border-indigo-500 hover:bg-indigo-50"
        @dragover.prevent
        @dragenter.prevent
        @drop.prevent="handleDrop"
        @click="triggerFileInput"
    >
        <input 
            ref="fileInput" 
            type="file" 
            class="hidden" 
            :accept="props.accept"
            :multiple="props.multiple"
            @change="handleFileChange" 
        />
        
        <slot></slot>
    </div>
</template>

<script setup>
import { ref } from 'vue';

const props = defineProps({
    accept: {
        type: String,
        default: 'image/*'
    },
    multiple: {
        type: Boolean,
        default: false
    }
});

const emit = defineEmits(['files-selected']);
const fileInput = ref(null);

const triggerFileInput = () => {
    if (fileInput.value) {
        fileInput.value.click();
    }
};

const handleDrop = (event) => {
    const files = event.dataTransfer.files;
    if (files.length) {
        emit('files-selected', Array.from(files));
    }
};

const handleFileChange = (event) => {
    const files = event.target.files;
    if (files.length) {
        emit('files-selected', Array.from(files));
    }
    event.target.value = null;
};


// 新增部分：使用 defineExpose 将 triggerFileInput 方法暴露给父组件
defineExpose({
  triggerFileInput
});

</script>