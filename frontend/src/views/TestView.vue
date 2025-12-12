<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const products = ref([])
const newName = ref('')
const newDescription = ref('')

const server = window.location.hostname       // t.ex. 192.168.0.15 eller localhost
const API_URL = `http://${server}:8000/api/products/`


onMounted(() => {
  fetchProducts()
  // Start the WebSocket connection when the app loads
  setupWebSocket()
})

function setupWebSocket() {
  // Note the "ws://" protocol instead of "http://"
  const socket = new WebSocket(`ws://${server}/ws/products/`)

  socket.onmessage = function(event) {
    const data = JSON.parse(event.data)
    const action = data.data.action
    const productData = data.data.document

    if (action === 'create') {
      // Only add if it's not already there (prevents duplicates for the creator)
      const exists = products.value.find(p => p.id === productData.id)
      if (!exists) {
        products.value.push(productData)
      }
    } 
    else if (action === 'delete') {
      // Remove the product with the matching ID
      products.value = products.value.filter(p => p.id !== productData.id)
    }
  }

  socket.onclose = function(e) {
    console.error('WebSocket closed unexpectedly');
  };
}

function fetchProducts() {
  axios.get(API_URL).then(res => products.value = res.data)
}

function createProduct() {
  if (!newName.value) return

  axios.post(API_URL, { name: newName.value, description: newDescription.value })
    .then(res => {
      // We still update locally for instant feedback
      const exists = products.value.find(p => p.id === res.data.id)
      if (!exists) {
        products.value.push(res.data)
      }
      newName.value = ''
      newDescription.value = ''
    })
}

function deleteProduct(id) {
  axios.delete(`${API_URL}${id}/`)
}
</script>

<template>
  <div class="app-container">
    <h1>Live Products</h1>
    
    <div class="form-container">
      <input v-model="newName" placeholder="Product Name" />
      <textarea v-model="newDescription" placeholder="Description (optional)"></textarea>
      <button @click="createProduct">Add Product</button>
    </div>

    <hr />

    <div v-if="products.length === 0">No products found.</div>

    <div v-else class="product-list">
      <div v-for="product in products" :key="product.id" class="card">
        <div class="header">
           <h2>{{ product.name }}</h2>
           <button class="delete-btn" @click="deleteProduct(product.id)">x</button>
        </div>
        <p>{{ product.description || 'No description' }}</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.app-container { max-width: 800px; margin: 0 auto; font-family: sans-serif; }
.form-container { display: flex; flex-direction: column; gap: 10px; background: #f4f4f4; padding: 20px; border-radius: 8px; }
.card { border: 1px solid #ddd; padding: 15px; margin-bottom: 10px; border-radius: 8px; }
.header { display: flex; justify-content: space-between; align-items: center; }
.delete-btn { background: #ff4444; color: white; border: none; padding: 5px 10px; cursor: pointer; border-radius: 4px; }
</style>
