<template>
  <div class="bg-white p-8 rounded-lg shadow-md w-full max-w-md">
    <h1 class="text-2xl font-bold mb-4 text-center">YouTube to MP3 Downloader</h1>
    <form @submit.prevent="onSubmit" class="space-y-4">
      <div>
        <label class="block text-gray-700 mb-2" for="url">YouTube URL</label>
        <input
          v-model="url"
          id="url"
          type="text"
          class="w-full px-3 py-2 border rounded focus:outline-none focus:ring focus:border-blue-300"
          placeholder="Paste YouTube video URL"
        />
        <p v-if="error" class="text-red-500 text-sm mt-1">{{ error }}</p>
      </div>
      <button
        type="submit"
        class="w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700 transition flex items-center justify-center"
        :disabled="loading"
      >
        <svg v-if="loading" class="animate-spin h-5 w-5 mr-2 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v4a4 4 0 00-4 4H4z"></path>
        </svg>
        {{ loading ? 'Processing...' : 'Download' }}
      </button>
    </form>
    <div v-if="tracks.length" class="mt-6">
      <h2 class="text-lg font-semibold mb-2 text-center">Available tracks:</h2>
      <ul class="space-y-2">
        <li v-for="track in sortedTracks" :key="track">
          <a
            class="text-blue-600 underline hover:text-blue-800"
            :href="`${API_URL}/downloaded/${videoFolder}/${encodeURIComponent(track)}`"
            target="_blank"
            download
          >
            {{ track }}
          </a>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL

const url = ref('')
const error = ref('')
const loading = ref(false)
const tracks = ref<string[]>([])
const videoFolder = ref('')

const sortedTracks = computed(() => {
  return tracks.value.sort((a, b) => {
    const aNumber = parseInt(a.split(' - ')[0])
    const bNumber = parseInt(b.split(' - ')[0])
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
    const response = await axios.post(`${API_URL}/download`, { url: url.value })
    tracks.value = response.data.files
    videoFolder.value = response.data.video_folder
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Download failed.'
  } finally {
    loading.value = false
  }
}
</script> 