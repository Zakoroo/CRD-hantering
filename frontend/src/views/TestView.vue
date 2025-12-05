<template>
  <div class="container">
    <div class="chat-box">
      <div v-for="msg in messages" :key="msg">{{ msg }}</div>
    </div>

    <input v-model="inputMessage" placeholder="Product name" />

    <button class="btn1" @click="createProduct(inputMessage)">
      Create product
    </button>

    <button class="btn2" @click="connectWS">
      Connect WS
    </button>

    <button class="btn3" @click="disconnectWS">
      Disconnect WS
    </button>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import api from '../services/api'

let socket = null
const messages = ref([])
const inputMessage = ref("")

//
// WEBSOCKET HANDLING
//
function connectWS() {
  socket = new WebSocket("ws://127.0.0.1:8000/ws/products/")

  socket.onopen = () => {
    messages.value.push("WS connected!")
  }

  socket.onmessage = (event) => {
    messages.value.push("WS message: " + event.data)
  }

  socket.onerror = () => {
    messages.value.push("WS error!")
  }

  socket.onclose = () => {
    messages.value.push("WS closed.")
  }
}

function disconnectWS() {
  if (socket) {
    socket.close()
    socket = null
  }
}

//
// TEST HTTP REQUEST – CREATE PRODUCT
//
async function createProduct(name) {
  try {
    const res = await api.post("/products/create/", {
      name: name,
    })
    messages.value.push("HTTP created: " + JSON.stringify(res.data))
  } catch (err) {
    console.error("Create product failed:", err)
    messages.value.push("HTTP error: " + err.message)
  }
}

onUnmounted(() => {
  if (socket) socket.close()
})
</script>

<style scoped>
.container {
  padding: 20px;
}

.chat-box {
  background: #eee;
  padding: 10px;
  height: 200px;
  overflow-y: scroll;
  margin-bottom: 10px;
}

.btn1, .btn2, .btn3 {
  margin-right: 10px;
}
</style>
