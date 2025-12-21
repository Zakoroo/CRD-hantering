import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useNavigationStore = defineStore('navigation', () => {
  // array stack varje item är en öppnad panel
  const history = ref([])

  // den sista panelen i stacken visas just nu
  const currentPanel = computed(() => {
    if (history.value.length === 0) return null
    return history.value[history.value.length - 1]
  })

  // finns det någon panel öppen?
  const hasOpenPanel = computed(() => {
    return history.value.length > 0
  })

  // finns det fler än 1 panel i historiken så användaren kan gå tillbaka?
  const canGoBack = computed(() => {
    return history.value.length > 1
  })

  // lägg till en ny panel i historiken
  function push(panel) {
    history.value.push(panel)
  }

  // gå tillbaka ett steg i historiken, ta bort senaste panel item
  function pop() {
    if (history.value.length > 0) {
      history.value.pop()
    }
    return currentPanel.value
  }

  // töm
  function clear() {
    history.value = []
  }

  // reset history när vi öppnar en ny panel från huvudvyn
  function setHistory(newHistory) {
    history.value = newHistory
  }

  return {
    history,

    currentPanel,
    hasOpenPanel,
    canGoBack,

    push,
    pop,
    clear,
    setHistory
  }
})
