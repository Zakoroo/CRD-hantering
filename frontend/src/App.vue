<script setup>
import { ref } from "vue";
import NavBar from './components/NavBar.vue'
import ProductList from './components/ProductList.vue'
import Tags from './components/Tags.vue'
import RequirementBoard from './components/RequirementBoard.vue'

// Test-data för requirements
const requirements = ref([
  {
    id: 1,
    title: "Exempel titel",
    description: "En beskrivande text.",
    importance: "MUST",
  },
  {
    id: 2,
    title: "Exempel titel",
    description: "En beskrivande text",
    importance: "SHOULD",
  },
  {
    id: 3,
    title: "Exempel titel",  
    description: "En beskrivande text",
    importance: "COULD",
  },
  {
    id: 4,
    title: "Exempel titel", 
    description: "En beskrivande text",
    importance: "ARCHITECTURE",
  },
  {
    id: 5,
    title: "Exempel titel",
    description: "En beskrivande text.",
    importance: "MUST",
  },
  {
    id: 6,
    title: "Exempel titel",
    description: "En beskrivande text.",
    importance: "MUST",
  },
  {
    id: 7,
    title: "Exempel titel",
    description: "En beskrivande text.",
    importance: "MUST",
  },
]);
</script>

<template>
<<<<<<< HEAD
  <header>
    <img alt="Vue logo" class="logo" src="@/assets/logo.svg" width="125" height="125" />

    <div class="wrapper">
      <HelloWorld msg="You did it!" />
      <nav>
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/about">About</RouterLink>
      </nav>
    </div>
  </header>

  <RouterView />
=======
  <div class="app-container">
    <NavBar />
    
    <main class="content-container">
      <aside class="sidebar">
        <ProductList class="product" />
        <Tags class="tags" />
      </aside>
      <RequirementBoard :requirements="requirements" class="board" />
    </main>
  </div>
>>>>>>> origin/main
</template>

<style scoped>
.app-container {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f9fafb;
  overflow: hidden;
}

.content-container {
  display: grid;
  grid-template-columns: 250px 1fr;
  height: calc(100vh - 60px);
  overflow: hidden;
  flex: 1;
}

.sidebar {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow: hidden;
}

.product {
  flex: 0 0 50%;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.tags {
  flex: 0 0 50%;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.board {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow: hidden;
}
</style>