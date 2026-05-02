<template>
  <div class="bg-gray-900/40 backdrop-blur-xl border border-white/10 p-10 rounded-3xl shadow-2xl shadow-indigo-500/10 w-full max-w-xl mx-4 transition-all duration-300">
    <div class="flex items-center justify-center mb-8 gap-3">
      <div class="p-3 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-2xl shadow-lg ring-1 ring-white/20">
        <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19V6l12-3v13M9 19c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zm12-3c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zM9 10l12-3"></path>
        </svg>
      </div>
      <h1 class="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-gray-100 to-gray-400">TrackExtract</h1>
    </div>
    
    <form @submit.prevent="onSubmit" class="space-y-6">
      <div class="space-y-2 relative">
        <label class="block text-sm font-medium text-gray-300 ml-1" for="url">YouTube URL</label>
        <div class="relative">
          <div class="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
            <svg class="w-5 h-5 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"></path></svg>
          </div>
          <input
            v-model="url"
            id="url"
            type="text"
            class="w-full pl-11 pr-4 py-3 bg-gray-950/50 border border-white/10 rounded-2xl text-gray-100 placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 focus:border-indigo-500 transition-all duration-300"
            placeholder="https://www.youtube.com/watch?v=..."
          />
        </div>
        <transition name="fade">
          <p v-if="error" class="text-red-400 text-sm mt-2 ml-1 font-medium bg-red-400/10 px-3 py-2 rounded-lg border border-red-400/20">{{ error }}</p>
        </transition>
      </div>
      
      <button
        type="submit"
        class="w-full bg-gradient-to-r from-indigo-500 relative overflow-hidden group to-purple-600 text-white font-semibold py-3.5 rounded-2xl hover:from-indigo-400 hover:to-purple-500 focus:ring-4 focus:ring-indigo-500/30 transition-all duration-300 flex items-center justify-center shadow-lg shadow-indigo-500/25"
        :disabled="loading"
      >
        <span class="absolute right-0 w-8 h-32 -mt-12 transition-all duration-1000 transform translate-x-12 bg-white opacity-10 rotate-12 group-hover:-translate-x-96 ease"></span>
        <svg v-if="loading" class="animate-spin h-5 w-5 mr-3 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v4a4 4 0 00-4 4H4z"></path>
        </svg>
        <svg v-else class="w-5 h-5 mr-3 group-hover:-translate-y-0.5 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path>
        </svg>
        {{ loading ? 'Extracting & Processing tracks...' : 'Download MP3 Tracks' }}
      </button>
    </form>
    
    <div v-if="tracks.length" class="mt-8 pt-6 border-t border-white/10">
      <div class="flex items-center justify-between mb-4">
        <h2 class="text-xl font-semibold text-gray-200">Available Tracks</h2>
        <span class="bg-indigo-500/20 text-indigo-300 text-xs px-3 py-1 rounded-full border border-indigo-500/30">{{ tracks.length }} found</span>
      </div>
      <transition-group name="list" tag="ul" class="space-y-3 mt-4 max-h-80 overflow-y-auto pr-2 custom-scrollbar">
        <li v-for="(track, index) in sortedTracks" :key="track" class="group" :style="{ animationDelay: `${index * 50}ms` }">
          <a
            class="flex items-center p-3 sm:p-4 bg-gray-900/50 hover:bg-gray-700/50 border border-white/5 hover:border-indigo-500/50 rounded-2xl transition-all duration-300"
            :href="`${API_URL}/downloaded/${videoFolder}/${encodeURIComponent(track)}`"
            target="_blank"
            download
          >
            <div class="flex-shrink-0 w-10 h-10 rounded-full bg-indigo-500/10 flex items-center justify-center mr-4 group-hover:bg-indigo-500/20 group-hover:scale-110 transition-transform">
              <svg class="w-5 h-5 text-indigo-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19V6l12-3v13M9 19c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zm12-3c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zM9 10l12-3"></path></svg>
            </div>
            <span class="flex-1 text-gray-300 font-medium whitespace-nowrap overflow-hidden text-ellipsis group-hover:text-white transition-colors">
              {{ track }}
            </span>
            <div class="ml-4 opacity-0 group-hover:opacity-100 transition-opacity">
              <svg class="w-5 h-5 text-indigo-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path></svg>
            </div>
          </a>
        </li>
      </transition-group>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || ''

const url = ref('')
const error = ref('')
const loading = ref(false)
const tracks = ref<string[]>([])
const videoFolder = ref('')

const sortedTracks = computed(() => {
  return tracks.value.sort((a, b) => {
    const aNumber = parseInt(a.split('-')[0]) || 0
    const bNumber = parseInt(b.split('-')[0]) || 0
    return aNumber - bNumber
  })
});

function isValidYoutubeUrl(url: string): boolean {
  return /^(https?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+$/.test(url)
}

const onSubmit = async () => {
  error.value = ''
  tracks.value = []
  videoFolder.value = ''
  if (!isValidYoutubeUrl(url.value)) {
    error.value = 'Please enter a valid YouTube URL.'
    return
  }
  loading.value = true
  try {
    const targetUrl = API_URL ? `${API_URL}/download` : `/download`
    const response = await axios.post(targetUrl, { url: url.value })
    tracks.value = response.data.files
    videoFolder.value = response.data.video_folder
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Download failed. Please try again or check the backend.'
  } finally {
    loading.value = false
  }
}
</script>

<style>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

.list-enter-active,
.list-leave-active {
  transition: all 0.5s ease;
}
.list-enter-from,
.list-leave-to {
  opacity: 0;
  transform: translateY(15px);
}
.list-move {
  transition: transform 0.5s ease;
}

/* Custom Scrollbar */
.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: rgba(99, 102, 241, 0.2);
  border-radius: 10px;
}
.custom-scrollbar::-webkit-scrollbar-thumb:hover {
  background-color: rgba(99, 102, 241, 0.4);
}
</style>