import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useTagsStore = defineStore('tags', () => {
  // Tillgängliga färger för tags
  const colors = [
    { name: 'red', bg: '#ef4444', text: '#ffffff' },
    { name: 'orange', bg: '#f97316', text: '#ffffff' },
    { name: 'amber', bg: '#f59e0b', text: '#ffffff' },
    { name: 'yellow', bg: '#fbbf24', text: '#78350f' },
    { name: 'lime', bg: '#84cc16', text: '#ffffff' },
    { name: 'green', bg: '#10b981', text: '#ffffff' },
    { name: 'emerald', bg: '#059669', text: '#ffffff' },
    { name: 'teal', bg: '#14b8a6', text: '#ffffff' },
    { name: 'cyan', bg: '#06b6d4', text: '#ffffff' },
    { name: 'sky', bg: '#0ea5e9', text: '#ffffff' },
    { name: 'blue', bg: '#3b82f6', text: '#ffffff' },
    { name: 'indigo', bg: '#6366f1', text: '#ffffff' },
    { name: 'violet', bg: '#8b5cf6', text: '#ffffff' },
    { name: 'purple', bg: '#a855f7', text: '#ffffff' },
    { name: 'fuchsia', bg: '#d946ef', text: '#ffffff' },
    { name: 'pink', bg: '#ec4899', text: '#ffffff' },
    { name: 'rose', bg: '#f43f5e', text: '#ffffff' },
  ]

  // Default tags
  const defaultTags = [
    { id: 1, label: 'el', color: 'red' },
    { id: 2, label: 'broms', color: 'yellow' },
    { id: 3, label: 'motor', color: 'green' },
    { id: 4, label: 'säkerhet', color: 'red' },
  ]

  // Ladda från localStorage eller använd default
  const loadFromStorage = (key, defaultValue) => {
    try {
      const stored = localStorage.getItem(key)
      return stored ? JSON.parse(stored) : defaultValue
    } catch (e) {
      console.error('Error loading from localStorage:', e)
      return defaultValue
    }
  }

  // State - ladda från localStorage
  const tags = ref(loadFromStorage('tags', defaultTags))

  // Alla tags som någonsin skapats (historik) - ladda från localStorage
  const allKnownTags = ref(loadFromStorage('allKnownTags', defaultTags))

  // Getters
  const allTags = computed(() => tags.value)

  const getTagColors = (colorName) => {
    const color = colors.find(c => c.name === colorName)
    return color || colors[0]
  }

  // Sök tags baserat på input (för autocomplete) - söker i ALLA tags som någonsin skapats
  const searchTags = (query) => {
    if (!query || query.trim() === '') {
      return []
    }

    const lowerQuery = query.toLowerCase().trim()
    return allKnownTags.value
      .filter(tag => tag.label.toLowerCase().startsWith(lowerQuery))
      .sort((a, b) => a.label.localeCompare(b.label))
  }

  // Spara till localStorage
  const saveToStorage = () => {
    try {
      localStorage.setItem('tags', JSON.stringify(tags.value))
      localStorage.setItem('allKnownTags', JSON.stringify(allKnownTags.value))
    } catch (e) {
      console.error('Error saving to localStorage:', e)
    }
  }

  // Actions
  const addTag = (label) => {
    if (!label || label.trim() === '') return null

    const trimmedLabel = label.trim()

    // Kolla om tag redan finns i aktiva tags
    const existingTag = tags.value.find(
      tag => tag.label.toLowerCase() === trimmedLabel.toLowerCase()
    )

    if (existingTag) {
      return existingTag
    }

    // Kolla om tag finns i historiken
    const knownTag = allKnownTags.value.find(
      tag => tag.label.toLowerCase() === trimmedLabel.toLowerCase()
    )

    if (knownTag) {
      // Tag fanns i historiken, lägg till den i aktiva tags igen
      tags.value.push(knownTag)
      saveToStorage()
      return knownTag
    }

    // Skapa helt ny tag
    const newId = allKnownTags.value.length > 0
      ? Math.max(...allKnownTags.value.map(t => t.id)) + 1
      : 1
    const randomColor = colors[Math.floor(Math.random() * colors.length)].name

    const newTag = {
      id: newId,
      label: trimmedLabel,
      color: randomColor
    }

    // Lägg till i både aktiva tags och historiken
    tags.value.push(newTag)
    allKnownTags.value.push(newTag)
    saveToStorage()
    return newTag
  }

  const removeTag = (tagId) => {
    tags.value = tags.value.filter(tag => tag.id !== tagId)
    saveToStorage()
  }

  return {
    tags,
    allTags,
    colors,
    getTagColors,
    searchTags,
    addTag,
    removeTag
  }
})
