<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useTagsStore } from '../stores/tags'

// Store
const tagsStore = useTagsStore()

// State för tags från store
const tags = computed(() => tagsStore.allTags)

// Ny tag input
const newTagLabel = ref('')
const showInput = ref(false)

// Autocomplete-förslag baserat på input
const suggestions = computed(() => {
  if (!newTagLabel.value) return []
  return tagsStore.searchTags(newTagLabel.value)
})

// Ta bort en tag
const removeTag = (tagId) => {
  tagsStore.removeTag(tagId)
}

// Visa input för ny tag
const showAddInput = () => {
  showInput.value = true
  // Focus input efter render
  setTimeout(() => {
    document.getElementById('new-tag-input')?.focus()
  }, 50)
}

// Lägg till ny tag
const addTag = () => {
  if (newTagLabel.value.trim()) {
    tagsStore.addTag(newTagLabel.value.trim())
    newTagLabel.value = ''
    showInput.value = false
  }
}

// Välj en tag från förslag
const selectSuggestion = () => {
  newTagLabel.value = ''
  showInput.value = false
}

// Avbryt lägg till
const cancelAdd = () => {
  newTagLabel.value = ''
  showInput.value = false
}

// Hantera Enter och Escape
const handleKeydown = (event) => {
  if (event.key === 'Enter') {
    addTag()
  } else if (event.key === 'Escape') {
    cancelAdd()
  }
}

// Hantera click utanför input
const handleClickOutside = (event) => {
  const tagInput = document.getElementById('new-tag-input')
  const tagsButton = document.querySelector('.tags-title-button')

  if (showInput.value &&
      tagInput &&
      !tagInput.contains(event.target) &&
      !tagsButton.contains(event.target)) {
    cancelAdd()
  }
}

// Lägg till och ta bort event listener
onMounted(() => {
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})

// Hämta färg för tag
const getTagColors = (colorName) => {
  return tagsStore.getTagColors(colorName)
}
</script>

<template>
  <div class="tags-container">
    <!-- Header -->
    <div class="tags-header">
      <button @click="showAddInput" class="tags-title-button">
        <i class="pi pi-plus"></i>
        <span>TAGS</span>
      </button>

      <!-- Input för ny tag i header -->
      <div v-if="showInput" class="tag-input-wrapper">
        <input
          id="new-tag-input"
          v-model="newTagLabel"
          @keydown="handleKeydown"
          type="text"
          placeholder="Tag namn..."
          class="tag-input"
          maxlength="20"
        />
        <!-- Autocomplete suggestions direkt under input -->
        <div v-if="suggestions.length > 0" class="suggestions-dropdown">
          <div
            v-for="tag in suggestions"
            :key="tag.id"
            class="suggestion-item"
            :style="{
              backgroundColor: getTagColors(tag.color).bg,
              color: getTagColors(tag.color).text
            }"
            @click="selectSuggestion(tag)"
          >
            {{ tag.label }}
          </div>
        </div>
      </div>
    </div>

    <!-- Tags content -->
    <div class="tags-content">

      <!-- Befintliga tags -->
      <div
        v-for="tag in tags"
        :key="tag.id"
        class="tag-badge"
        :style="{
          backgroundColor: getTagColors(tag.color).bg,
          color: getTagColors(tag.color).text
        }"
      >
        <span class="tag-label">{{ tag.label }}</span>
        <button
          @click="removeTag(tag.id)"
          class="tag-remove"
          aria-label="Remove tag"
        >
          <i class="pi pi-times"></i>
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.tags-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  border-style: var(--tw-border-style);
  border-width: 1px;
  border-color: var(--color-gray-200);
  overflow: hidden;
}

.tags-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 16px;
  border-style: var(--tw-border-style);
  border-width: 1px;
  border-bottom-width: 2px;
  border-color: var(--color-gray-200);
  background-color: var(--color-gray-50);
  flex-shrink: 0;
  height: 34px;
  position: relative;
  z-index: 2;
  --tw-shadow: 0 10px 15px -3px var(--tw-shadow-color, rgb(0 0 0 / 0.1)), 0 4px 6px -4px var(--tw-shadow-color, rgb(0 0 0 / 0.1));
  box-shadow: var(--tw-inset-shadow), var(--tw-inset-ring-shadow), var(--tw-ring-offset-shadow), var(--tw-ring-shadow), var(--tw-shadow);
}

.tags-title-button {
  display: flex;
  align-items: center;
  gap: 4px;
  background: none;
  border: none;
  cursor: pointer;
  padding: 0;
  color: #374151;
  transition: color 0.15s;
  flex-shrink: 0;
}

.tags-title-button:hover {
  color: #1f2937;
}

.tags-title-button i {
  font-size: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.tags-title-button span {
  font-size: 12px;
  font-weight: 600;
  padding-left: 4px;
}

.tags-content {
  flex: 1;
  padding: 16px;
  overflow-y: auto;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-content: flex-start;
}

.tag-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 500;
  cursor: default;
  transition: all 0.15s;
}

.tag-label {
  user-select: none;
}

.tag-remove {
  display: flex;
  align-items: center;
  justify-content: center;
  background: none;
  border: none;
  cursor: pointer;
  padding: 2px;
  border-radius: 3px;
  transition: background-color 0.15s;
  color: inherit;
}

.tag-remove:hover {
  background-color: rgba(0, 0, 0, 0.1);
}

.tag-remove i {
  font-size: 10px;
}

.tag-input-wrapper {
  display: flex;
  flex: 1;
  position: relative;
}

.tag-input {
  padding: 4px 8px;
  border: 1.5px solid #9ca3af;
  border-radius: 4px;
  font-size: 12px;
  outline: none;
  background-color: white;
  color: #374151;
  flex: 1;
  min-width: 0;
  height: 26px;
  width: 20px;
  line-height: 1.2;
}

.tag-input:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 1px #3b82f6;
}

.suggestions-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  margin-top: 4px;
  background: white;
  border: 1px solid #d1d5db;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  max-height: 150px;
  overflow-y: auto;
  z-index: 10;
}

.suggestion-item {
  padding: 4px 8px;
  font-size: 12px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.15s;
  user-select: none;
}

.suggestion-item:hover {
  opacity: 0.85;
}

.suggestion-item:not(:last-child) {
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
}
</style>