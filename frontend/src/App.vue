<template>
  <div style="padding: 20px; max-width: 600px; margin: 0 auto;">
    <h1>🎉 Spring Festival Recommender</h1>
    <input v-model="userId" placeholder="Enter User ID (e.g. user_001)" style="width: 100%; padding: 8px; margin: 10px 0;" />
    <button @click="fetchRecommend" style="padding: 8px 16px; background: #409EFF; color: white; border: none; cursor: pointer;">Get Recommendations</button>
    
    <div v-if="loading" style="margin-top: 20px;">Loading...</div>
    
    <div v-for="item in recommendations" :key="item.sku_id" style="margin-top: 15px; padding: 10px; border: 1px solid #ddd; border-radius: 4px;">
      <strong>{{ item.name }}</strong><br/>
      <em>Reason: {{ item.reason }}</em>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const userId = ref('user_001')
const recommendations = ref([])
const loading = ref(false)

const fetchRecommend = async () => {
  loading.value = true
  try {
    const response = await fetch(`http://localhost:8000/recommend?user_id=${userId.value}`)
    recommendations.value = await response.json()
  } catch (error) {
    console.error('Fetch failed:', error)
    alert('Recommendation service unavailable. Please check if backend is running.')
  }
  loading.value = false
}
</script>