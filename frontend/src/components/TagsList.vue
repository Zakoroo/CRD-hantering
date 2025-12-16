<script setup>
import { ref, computed } from 'vue'
import { useTagsStore } from '../stores/tags'

// Store
const tagsStore = useTagsStore()

// State för tags från store
const tags = computed(() => tagsStore.allTags)

// Ny tag input
const showInput = ref(false)
const inputRef = ref(null)
const newTagLabel = ref('')

// Autocomplete-förslag baserat på input
const suggestions = computed(() => {
  if (!newTagLabel.value) return []
  return tagsStore.searchTags(newTagLabel.value)
})

// Ta bort en tag
const removeTag = (tagId) => {
  tagsStore.removeTag(tagId)
}

// Toggle input
const toggleInput = () => {
  showInput.value = !showInput.value
  if (showInput.value) {
    // Focus input efter render
    setTimeout(() => {
      document.getElementById('new-tag-input')?.focus()
    }, 50)
  }
}

// Hantera Enter
const handleEnter = (event) => {
  if (event.key === 'Enter') {
    if (newTagLabel.value.trim() === '') return
    tagsStore.addTag(newTagLabel.value.trim())
    newTagLabel.value = ''
    showInput.value = false
  }
}

// Välj en tag från förslag
const selectSuggestion = (tag) => {
  tagsStore.addTag(tag.label)
  newTagLabel.value = ''
  showInput.value = false
}

// Hantera blur
const handleBlur = () => {
  setTimeout(() => {
    newTagLabel.value = ''
    showInput.value = false
  }, 100)
}

// Hämta färg för tag
const getTagColors = (colorName) => {
  return tagsStore.getTagColors(colorName)
}
</script>

<template>
  <div class="tags-container">
    <!-- Header -->
    <div class="tags-header">
      <!-- Hela knappen är klickbar -->
      <button @click="toggleInput" class="tags-button">
        <i class="pi pi-plus"></i>
        <span>TAGS</span>
      </button>

      <!-- Input för ny tag i header -->
      <div v-if="showInput" class="tag-input-container">
        <input
          ref="inputRef"
          id="new-tag-input"
          v-model="newTagLabel"
          class="tag-input"
          type="text"
          placeholder="New tag"
          @blur="handleBlur"
          @keyup.enter="handleEnter"
        />

        <!-- Autocomplete suggestions -->
        <div v-if="suggestions.length > 0" class="suggestions-dropdown">
          <div
            v-for="tag in suggestions"
            :key="tag.id"
            class="suggestion-item"
            :style="{
              backgroundColor: getTagColors(tag.color).bg,
              color: getTagColors(tag.color).text
            }"
            @mousedown.prevent="selectSuggestion(tag)"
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
  gap: 8px;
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

.tags-button {
  display: flex;
  align-items: center;
  gap: 4px;
  background: none;
  border: none;
  cursor: pointer;
  padding: 0;
  outline: none;
  color: #374151;
  transition: color 0.15s;
}

.tags-button:hover {
  color: #1f2937;
}

.tags-button i {
  font-size: 10px;
  padding: 2px;
  border-radius: 2px;
  transition: background-color 0.15s;
}

.tags-button:hover i {
  background-color: rgba(156, 163, 175, 0.2);
}

.tags-button span {
  font-size: 12px;
  font-weight: 600;
}

.tag-input-container {
  display: flex;
  flex: 1;
  position: relative;
}

.tag-input {
  flex: 1;
  max-width: 150px;
  height: 24px;
  padding: 0 8px;
  border: 1px solid #9ca3af;
  border-radius: 3px;
  font-size: 12px;
  font-weight: 400;
  outline: none;
  background-color: white;
  color: #374151;
}

.tag-input::placeholder {
  color: #9ca3af;
  font-weight: 300;
}

.tag-input:focus {
  outline: none;
  border-color: #6b7280;
}

.suggestions-dropdown {
  position: absolute;
  top: 100%;
  left: 0;
  margin-top: 4px;
  background: white;
  border: 1px solid #d1d5db;
  border-radius: 4px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  max-height: 150px;
  overflow-y: auto;
  z-index: 10;
  min-width: 150px;
}

.suggestion-item {
  padding: 6px 10px;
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
</style>
