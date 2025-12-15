<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'

// --- State ---
const products = ref([])
const tags = ref([])
const productTags = ref([]) 
const activeFilterTagId = ref(null)

// --- Forms ---
const newProductName = ref('')
const newTagName = ref('')
const selectedProductForLink = ref(null)
const selectedTagForLink = ref(null)

const server = window.location.hostname       // e.g 192.168.0.15 or localhost
const API_BASE = `http://${server}:8000/api`
const WS_URL = `ws://${server}:8000/ws/gateway/`

// --- Computed ---
const filteredProducts = computed(() => {
  if (!activeFilterTagId.value) return products.value
  const matchingLinks = productTags.value.filter(pt => pt.tag === activeFilterTagId.value)
  const productIds = matchingLinks.map(pt => pt.product)
  return products.value.filter(p => productIds.includes(p.id))
})

// --- WebSocket ---
onMounted(() => {
  fetchAllData()
  setupWebSocket()
})

function setupWebSocket() {
  const socket = new WebSocket(WS_URL)

  socket.onopen = () => {
    console.log("Connected to Gateway.")
    const groups = ['products', 'tags', 'producttags']
    groups.forEach(group => socket.send(JSON.stringify({ command: 'join', group: group })))
  }

  socket.onmessage = (event) => {
    const payload = JSON.parse(event.data).data 
    switch (payload.model) {
      case 'product': handleUpdate(products, payload); break;
      case 'tag': handleUpdate(tags, payload); break;
      case 'producttag': handleUpdate(productTags, payload); break;
    }
  }
}

function handleUpdate(refArray, { action, data }) {
  if (action === 'create' && !refArray.value.find(i => i.id === data.id)) {
    refArray.value.push(data)
  } else if (action === 'delete') {
    refArray.value = refArray.value.filter(i => i.id !== data.id)
  }
}

// --- API Calls ---
async function fetchAllData() {
  const [pRes, tRes, ptRes] = await Promise.all([
    axios.get(`${API_BASE}/products/`),
    axios.get(`${API_BASE}/tags/`),
    axios.get(`${API_BASE}/producttags/`)
  ])
  products.value = pRes.data
  tags.value = tRes.data
  productTags.value = ptRes.data
}

function createProduct() {
  if(!newProductName.value) return;
  axios.post(`${API_BASE}/products/`, { name: newProductName.value })
  newProductName.value = ''
}

function createTag() {
  if(!newTagName.value) return;
  // FIX: Generate a pleasing pastel color to satisfy the model requirement
  const randomColor = '#' + Math.floor(Math.random()*16777215).toString(16).padStart(6, '0');

  axios.post(`${API_BASE}/tags/`, { 
    name: newTagName.value,
    color: randomColor // Sending the color now!
  })
  newTagName.value = ''
}

function linkProductToTag() {
  if (!selectedProductForLink.value || !selectedTagForLink.value) return
  axios.post(`${API_BASE}/producttags/`, {
    product: selectedProductForLink.value,
    tag: selectedTagForLink.value
  })
}

function setFilter(tagId) {
  activeFilterTagId.value = activeFilterTagId.value === tagId ? null : tagId
}

// Helper to get tag details for a specific product
function getProductTags(productId) {
  const links = productTags.value.filter(pt => pt.product === productId)
  return links.map(link => tags.value.find(t => t.id === link.tag)).filter(Boolean)
}
</script>

<template>
  <div class="dashboard">
    <header class="app-header">
      <h1>📦 Inventory<span class="highlight">Flow</span></h1>
      <div class="status-dot"></div>
    </header>

    <div class="layout-grid">
      
      <aside class="sidebar">
        <div class="control-card">
          <h3>Create Product</h3>
          <div class="input-group">
            <input v-model="newProductName" placeholder="Ex. Wireless Mouse" @keyup.enter="createProduct">
            <button @click="createProduct" class="btn-primary">+</button>
          </div>
        </div>

        <div class="control-card">
          <h3>Create Tag</h3>
          <div class="input-group">
            <input v-model="newTagName" placeholder="Ex. Urgent" @keyup.enter="createTag">
            <button @click="createTag" class="btn-secondary">+</button>
          </div>
        </div>

        <div class="control-card">
          <h3>Link Tags</h3>
          <div class="stack">
            <select v-model="selectedProductForLink">
              <option :value="null">Select Product...</option>
              <option v-for="p in products" :key="p.id" :value="p.id">{{ p.name }}</option>
            </select>
            <select v-model="selectedTagForLink">
              <option :value="null">Select Tag...</option>
              <option v-for="t in tags" :key="t.id" :value="t.id">{{ t.name }}</option>
            </select>
            <button @click="linkProductToTag" class="btn-block" :disabled="!selectedProductForLink || !selectedTagForLink">Link</button>
          </div>
        </div>
      </aside>

      <main class="content-area">
        
        <div class="filter-bar">
          <span class="filter-label">Filter:</span>
          <button 
            class="filter-pill" 
            :class="{ active: activeFilterTagId === null }"
            @click="setFilter(null)"
          >
            All
          </button>
          <button 
            v-for="tag in tags" 
            :key="tag.id" 
            class="filter-pill"
            :class="{ active: activeFilterTagId === tag.id }"
            :style="{ '--tag-color': tag.color }"
            @click="setFilter(tag.id)"
          >
            {{ tag.name }}
          </button>
        </div>

        <div class="product-grid">
          <transition-group name="list">
            <div v-for="product in filteredProducts" :key="product.id" class="product-card">
              <div class="card-header">
                <h2>{{ product.name }}</h2>
                <span class="id-badge">#{{ product.id }}</span>
              </div>
              
              <div class="tag-container">
                <span 
                  v-for="tag in getProductTags(product.id)" 
                  :key="tag.id" 
                  class="tag-chip"
                  :style="{ backgroundColor: tag.color }"
                >
                  {{ tag.name }}
                </span>
                <span v-if="getProductTags(product.id).length === 0" class="no-tags">No tags</span>
              </div>
            </div>
          </transition-group>
        </div>
        
        <div v-if="filteredProducts.length === 0" class="empty-state">
          No products found matching this filter.
        </div>

      </main>
    </div>
  </div>
</template>

<style scoped>
/* Variables & Reset */
:root {
  --primary: #3b82f6;
  --secondary: #10b981;
  --bg: #f3f4f6;
  --surface: #ffffff;
  --text: #1f2937;
  --border: #e5e7eb;
}

.dashboard {
  font-family: 'Inter', system-ui, sans-serif;
  background-color: var(--bg);
  min-height: 100vh;
  color: var(--text);
  padding: 20px;
}

/* Header */
.app-header {
  display: flex;
  align-items: center;
  margin-bottom: 30px;
}
.app-header h1 {
  font-size: 1.5rem;
  font-weight: 700;
  margin: 0;
}
.highlight { color: var(--primary); }
.status-dot {
  width: 10px; height: 10px; background: #22c55e; border-radius: 50%; margin-left: 15px;
  box-shadow: 0 0 0 4px rgba(34, 197, 94, 0.2);
}

/* Layout */
.layout-grid {
  display: grid;
  grid-template-columns: 300px 1fr;
  gap: 30px;
}

/* Sidebar & Forms */
.sidebar { display: flex; flex-direction: column; gap: 20px; }

.control-card {
  background: var(--surface);
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}
.control-card h3 {
  margin-top: 0;
  font-size: 0.9rem;
  text-transform: uppercase;
  color: #6b7280;
  letter-spacing: 0.05em;
  margin-bottom: 15px;
}

.input-group { display: flex; gap: 8px; }
.input-group input {
  flex: 1;
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  outline: none;
}
.input-group input:focus { border-color: var(--primary); }

.stack { display: flex; flex-direction: column; gap: 10px; }
.stack select {
  padding: 8px; border: 1px solid var(--border); border-radius: 6px; background: white;
}

/* Buttons */
button { cursor: pointer; border: none; font-weight: 600; border-radius: 6px; transition: all 0.2s; }
.btn-primary { background: var(--primary); color: white; padding: 8px 15px; }
.btn-primary:hover { background: #2563eb; }
.btn-secondary { background: var(--secondary); color: white; padding: 8px 15px; }
.btn-secondary:hover { background: #059669; }
.btn-block { background: #1f2937; color: white; padding: 10px; width: 100%; }
.btn-block:disabled { opacity: 0.5; cursor: not-allowed; }

/* Filter Bar */
.filter-bar {
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
}
.filter-label { font-weight: 600; color: #6b7280; margin-right: 10px; }

.filter-pill {
  background: white;
  border: 1px solid var(--border);
  padding: 6px 16px;
  border-radius: 20px;
  font-size: 0.9rem;
  color: #4b5563;
}
.filter-pill:hover { border-color: #9ca3af; }
.filter-pill.active {
  background: #1f2937;
  color: white;
  border-color: #1f2937;
}

/* Product Grid */
.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
}

.product-card {
  background: var(--surface);
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  transition: transform 0.2s, box-shadow 0.2s;
  border: 1px solid transparent;
}
.product-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
  border-color: var(--border);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: start;
  margin-bottom: 15px;
}
.card-header h2 { margin: 0; font-size: 1.1rem; color: #111827; }
.id-badge { font-size: 0.75rem; color: #9ca3af; }

.tag-container {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.tag-chip {
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 600;
  color: #1f2937; /* Dark text usually works well on pastel colors */
}
.no-tags { font-size: 0.8rem; color: #9ca3af; font-style: italic; }

.empty-state {
  text-align: center;
  padding: 40px;
  color: #9ca3af;
  font-size: 1.1rem;
}

/* Animations */
.list-enter-active,
.list-leave-active {
  transition: all 0.3s ease;
}
.list-enter-from,
.list-leave-to {
  opacity: 0;
  transform: scale(0.95);
}
</style>