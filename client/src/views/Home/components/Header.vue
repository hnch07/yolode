<template>
    <header class="text-left w-full flex items-baseline mb-8 pt-2">
      <!-- 紧凑标题 -->
      <h1
        class="text-xl sm:text-4xl font-extrabold tracking-tight 
               bg-gradient-to-r from-blue-500 via-indigo-500 to-purple-600 
               bg-clip-text text-transparent drop-shadow-sm animate-gradient">
               创合AI检测平台
      </h1>
  
      <!-- 副标题 -->
      <p class=" text-sm ml-8 text-slate-600 max-w-xl  leading-snug">
        上传图片或开启摄像头，体验
        <span class="font-semibold text-blue-600">前沿的目标检测</span>
        技术，精准识别万物。
      </p>
    </header>
  </template>
  
  <script setup lang="ts">
  </script>
  
  <style scoped>
  @keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
  }
  
  .animate-gradient {
    background-size: 200% 200%;
    animation: gradientMove 4s ease infinite;
  }
  </style>
  