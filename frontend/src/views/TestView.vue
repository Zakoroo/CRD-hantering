<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import axios from 'axios'

// --- CONFIGURATION ---
const server = window.location.hostname
const API_BASE = `http://${server}:8000/api`
// Note: 'ws://' for local, 'wss://' for production
const WS_URL = `ws://${server}:8000/ws/gateway/`

// --- STATE ---
const connectionStatus = ref('Disconnected') // Visual indicator
const products = ref([])
const tags = ref([])
const requirements = ref([])

// --- FORMS ---
const productForm = ref({ title: '' })
const tagForm = ref({ name: '', color: '#3b82f6' })
const reqForm = ref({ 
  title: '', 
  importance: 'MUST', 
  productIds: [], 
  tagsIds: [] 
})

let socket = null
let reconnectInterval = null

// --- LIFECYCLE ---
onMounted(() => {
  fetchInitialData()
  connectWebSocket()
})

onUnmounted(() => {
  if (socket) socket.close()
  if (reconnectInterval) clearInterval(reconnectInterval)
})

// --- 1. API: INITIAL FETCH ---
async function fetchInitialData() {
  try {
    const [pRes, tRes, rRes] = await Promise.all([
      axios.get(`${API_BASE}/products/`),
      axios.get(`${API_BASE}/tags/`),
      axios.get(`${API_BASE}/requirements/`)
    ])
    products.value = pRes.data
    tags.value = tRes.data
    requirements.value = rRes.data
  } catch (err) {
    console.error("Failed to fetch initial data:", err)
  }
}

// --- 2. WEBSOCKET LOGIC (THE CORE) ---
function connectWebSocket() {
  socket = new WebSocket(WS_URL)

  socket.onopen = () => {
    connectionStatus.value = 'Connected'
    console.log("🟢 WebSocket Connected")
    
    // We must 'join' the groups to receive updates
    const groups = ['products', 'tags', 'requirements']
    groups.forEach(group => {
      socket.send(JSON.stringify({ command: 'join', group: group }))
    })
  }

  socket.onmessage = (event) => {
    // 1. Parse the incoming string
    const message = JSON.parse(event.data)
    
    // 2. Extract the payload (Your backend wraps it in a 'data' key)
    const payload = message.data || message
    
    console.log("📩 Received:", payload) // Debug log

    // 3. Route to correct list
    switch (payload.model) {
      case 'product': handleRealtimeUpdate(products, payload); break;
      case 'tag': handleRealtimeUpdate(tags, payload); break;
      case 'requirement': handleRealtimeUpdate(requirements, payload); break;
    }
  }

  socket.onclose = () => {
    connectionStatus.value = 'Disconnected'
    console.log("🔴 WebSocket Disconnected. Reconnecting in 3s...")
    setTimeout(connectWebSocket, 3000) // Auto-reconnect
  }

  socket.onerror = (err) => {
    console.error("WebSocket Error:", err)
    socket.close()
  }
}

// Universal handler for Create/Update/Delete
function handleRealtimeUpdate(listRef, { action, data }) {
  if (action === 'create') {
    // Check if exists to prevent duplicates
    if (!listRef.value.find(i => i.id === data.id)) {
      listRef.value.unshift(data)
    }
  } else if (action === 'update') {
    const idx = listRef.value.findIndex(i => i.id === data.id)
    if (idx !== -1) listRef.value[idx] = data
  } else if (action === 'delete') {
    listRef.value = listRef.value.filter(i => i.id !== data.id)
  }
}

// --- 3. ACTIONS (SENDING DATA) ---
async function createProduct() {
  if (!productForm.value.title) return
  await axios.post(`${API_BASE}/products/`, productForm.value)
  productForm.value.title = ''
}

async function createTag() {
  if (!tagForm.value.name) return
  await axios.post(`${API_BASE}/tags/`, tagForm.value)
  tagForm.value.name = ''
}

async function createRequirement() {
  if (!reqForm.value.title) return
  await axios.post(`${API_BASE}/requirements/`, reqForm.value)
  // Reset Title only, keep logic settings
  reqForm.value.title = ''
}

async function deleteItem(endpoint, id) {
  if(!confirm("Delete this item?")) return;
  await axios.delete(`${API_BASE}/${endpoint}/${id}/`)
}

// Display Helpers
const getTitles = (ids, list) => ids.map(id => list.find(x => x.id === id)?.title || id).join(', ')
const getNames = (ids, list) => ids.map(id => list.find(x => x.id === id)?.name || id).join(', ')
</script>

<template>
  <div class="container">
    <div class="header">
      <h1>CRD Live Demo</h1>
      <div class="status-badge" :class="connectionStatus.toLowerCase()">
        <span class="dot">●</span> {{ connectionStatus }}
      </div>
    </div>

    <div class="grid-forms">
      
      <div class="card">
        <h3>1. New Product</h3>
        <div class="input-row">
          <input v-model="productForm.title" placeholder="e.g. Mobile App" @keyup.enter="createProduct">
          <button @click="createProduct">Add</button>
        </div>
      </div>

      <div class="card">
        <h3>2. New Tag</h3>
        <div class="input-row">
          <input v-model="tagForm.name" placeholder="e.g. High Priority" @keyup.enter="createTag">
          <input type="color" v-model="tagForm.color" class="color-picker">
          <button @click="createTag">Add</button>
        </div>
      </div>

      <div class="card full">
        <h3>3. New Requirement</h3>
        <div class="form-stack">
          <div class="input-row">
            <input v-model="reqForm.title" placeholder="Requirement Title" class="wide-input">
            <select v-model="reqForm.importance">
              <option>MUST</option>
              <option>SHOULD</option>
              <option>COULD</option>
              <option>ARCHITECTURE</option>
            </select>
            <button class="primary" @click="createRequirement">Create</button>
          </div>
          
          <div class="multi-select-row">
            <div class="col">
              <label>Link Products:</label>
              <select multiple v-model="reqForm.productIds" class="multi-box">
                <option v-for="p in products" :key="p.id" :value="p.id">{{ p.title }}</option>
              </select>
            </div>
            <div class="col">
              <label>Link Tags:</label>
              <select multiple v-model="reqForm.tagsIds" class="multi-box">
                <option v-for="t in tags" :key="t.id" :value="t.id">{{ t.name }}</option>
              </select>
            </div>
          </div>
        </div>
      </div>
    </div>

    <hr>

    <div class="data-lists">
      
      <div class="list-main">
        <h2>Requirements List ({{ requirements.length }})</h2>
        <table>
          <thead>
            <tr>
              <th width="50">ID</th>
              <th width="80">Group</th>
              <th>Title</th>
              <th>Status</th>
              <th>Links</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="r in requirements" :key="r.id">
              <td>{{ r.id }}</td>
              <td>{{ r.groupId || '-' }}</td>
              <td><b>{{ r.title }}</b></td>
              <td><span class="badge" :class="r.importance">{{ r.importance }}</span></td>
              <td class="small-text">
                P: {{ getTitles(r.productIds, products) }}<br>
                T: {{ getNames(r.tagsIds, tags) }}
              </td>
              <td>
                <button class="danger-btn" @click="deleteItem('requirements', r.id)">×</button>
              </td>
            </tr>
            <tr v-if="requirements.length === 0">
              <td colspan="6" style="text-align:center; color:#999;">No requirements yet.</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="list-side">
        <div class="mini-list">
          <h4>Products</h4>
          <ul>
            <li v-for="p in products" :key="p.id">
              {{ p.title }}
              <span class="del" @click="deleteItem('products', p.id)">×</span>
            </li>
          </ul>
        </div>
        <div class="mini-list">
          <h4>Tags</h4>
          <ul>
            <li v-for="t in tags" :key="t.id">
              <span :style="{color:t.color}">■</span> {{ t.name }}
              <span class="del" @click="deleteItem('tags', t.id)">×</span>
            </li>
          </ul>
        </div>
      </div>

    </div>
  </div>
</template>

<style scoped>
/* BASIC RESET & FONT */
.container { max-width: 1000px; margin: 0 auto; padding: 20px; font-family: 'Segoe UI', sans-serif; color: #333; }
h1, h2, h3, h4 { margin: 0 0 10px 0; }
hr { border: 0; border-top: 1px solid #eee; margin: 30px 0; }

/* HEADER & STATUS */
.header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.status-badge { padding: 5px 12px; border-radius: 20px; font-weight: bold; font-size: 0.9em; }
.status-badge.connected { background: #d1fae5; color: #065f46; }
.status-badge.disconnected { background: #fee2e2; color: #991b1b; }
.dot { margin-right: 5px; }

/* FORMS GRID */
.grid-forms { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.card { background: #f9fafb; border: 1px solid #e5e7eb; padding: 15px; border-radius: 8px; }
.card.full { grid-column: span 2; background: #fff; border-color: #d1d5db; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }

.input-row { display: flex; gap: 10px; }
input, select { padding: 8px; border: 1px solid #ccc; border-radius: 4px; flex: 1; }
.color-picker { flex: 0 0 50px; padding: 2px; height: 35px; }
.wide-input { flex: 2; }
.multi-select-row { display: flex; gap: 20px; margin-top: 10px; }
.col { flex: 1; }
.multi-box { width: 100%; height: 80px; margin-top: 5px; }

/* BUTTONS */
button { cursor: pointer; padding: 8px 15px; border: none; border-radius: 4px; background: #e5e7eb; font-weight: 600; }
button:hover { background: #d1d5db; }
button.primary { background: #3b82f6; color: white; }
button.primary:hover { background: #2563eb; }
.danger-btn { background: transparent; color: #ef4444; font-size: 1.2em; padding: 0 5px; }
.danger-btn:hover { background: #fee2e2; }

/* LISTS & TABLES */
.data-lists { display: flex; gap: 30px; }
.list-main { flex: 3; }
.list-side { flex: 1; display: flex; flex-direction: column; gap: 20px; }

table { width: 100%; border-collapse: collapse; font-size: 0.9em; }
th { text-align: left; background: #f3f4f6; padding: 10px; border-bottom: 2px solid #e5e7eb; }
td { padding: 10px; border-bottom: 1px solid #eee; vertical-align: middle; }
.small-text { font-size: 0.85em; color: #666; line-height: 1.4; }

/* SIDE LISTS */
.mini-list { background: #f9fafb; padding: 10px; border-radius: 8px; border: 1px solid #eee; }
.mini-list ul { list-style: none; padding: 0; margin: 0; }
.mini-list li { display: flex; justify-content: space-between; padding: 5px 0; border-bottom: 1px dashed #eee; font-size: 0.9em; }
.del { cursor: pointer; color: #ef4444; font-weight: bold; }

/* IMPORTANCE COLORS */
.badge { padding: 3px 8px; border-radius: 4px; color: white; font-size: 0.8em; }
.badge.MUST { background: #ef4444; }
.badge.SHOULD { background: #f59e0b; }
.badge.COULD { background: #10b981; }
.badge.ARCHITECTURE { background: #6366f1; }
</style>