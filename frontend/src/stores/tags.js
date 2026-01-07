import { defineStore } from "pinia"
import { ref, computed } from "vue"
import { tagService } from "@/services/tagService"


export const useTagsStore = defineStore('tags', () => {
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
    { name: 'rose', bg: '#f43f5e', text: '#ffffff' }
  ]

  const tags = ref([])
  const allKnownTags = ref([])
  const allTags = computed(() => tags.value)

  const fetchAllTags = async () => {
    const response = await tagService.getAllTags()
    if (response instanceof Error){
      console.error("Failed to fetch tags:", response)
    } else {
      allKnownTags.value = response.map(tag => ({id: tag.id, label: tag.name, color: colors[Math.floor(Math.random() * colors.length)].name}))
    }
  }

  const getTagColors = (colorName) => {
    const color = colors.find(c => c.name === colorName)
    if (color) return color

    if (colorName && colorName.startsWith('#')) {
      const brightness = getBrightness(colorName)
      return {
        name: colorName,
        bg: colorName,
        text: brightness > 128 ? '#000000' : '#ffffff'
      }
    }

    return colors[0]
  }

  const getBrightness = (hex) => {
    const color = hex.replace('#', '')
    const r = parseInt(color.substr(0, 2), 16)
    const g = parseInt(color.substr(2, 2), 16)
    const b = parseInt(color.substr(4, 2), 16)
    return (r * 299 + g * 587 + b * 114) / 1000
  }

  const searchTags = (query) => {
    if (!query || query.trim() === '') return []
    const lowerQuery = query.toLowerCase().trim()
    return allKnownTags.value
      .filter(tag => tag.label.toLowerCase().startsWith(lowerQuery))
      .sort((a, b) => a.label.localeCompare(b.label))
  }


  const addTag = (newTag) => {
    const tag = {id: newTag.id, label: newTag.name, color: colors[Math.floor(Math.random() * colors.length)].name}
    allKnownTags.value.push(tag)
    return newTag
  }

  const selectTag = (tagId) => {
    const tag = allKnownTags.value.find(tag => tag.id === tagId)
    if (!tag) return
    tags.value.push(tag)
  }

  const removeTag = (tagId) => {
    tags.value = tags.value.filter(tag => tag.id !== tagId)
  }

  return {
    tags,
    allTags,
    allKnownTags,
    colors,
    getTagColors,
    searchTags,
    addTag,
    removeTag,
    selectTag,
    fetchAllTags
  }
})
