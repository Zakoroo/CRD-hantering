<template>
  <div>
    <div class="flex justify-between items-center">
      <h3 class="font-semibold mb-1">Description</h3>

      <div class="relative">
        <button class="text-lg leading-none px-1" @click.stop="toggleMenu">...</button>
        <div
          v-if="showMenu"
          class="absolute right-0 mt-1 w-28 bg-white border border-gray-200 rounded shadow text-xs z-10"
        >
          <button class="block w-full text-left px-2 py-1 hover:bg-gray-100" @click="startEdit">
            Edit
          </button>
        </div>
      </div>
    </div>

    <p v-if="!editing" class="text-gray-700 whitespace-pre-wrap">
      <template v-if="description">
        {{ description }}
      </template>
      <span v-else class="text-xs text-gray-500 cursor-pointer" @click="startEdit">
        Click to add description...
      </span>
    </p>

    <textarea
      v-else
      v-model="localDescription"
      rows="4"
      class="w-full border border-gray-300 px-2 py-1 text-sm"
      @blur="stopEdit"
      @keyup.enter.prevent="stopEdit"
    ></textarea>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'

const props = defineProps({
  description: {
    type: String,
    default: '',
  },
})

const emit = defineEmits(['update:description'])

const showMenu = ref(false)
const editing = ref(false)
const localDescription = ref(props.description)

watch(
  () => props.description,
  (val) => {
    if (!editing.value) {
      localDescription.value = val
    }
  },
)

function resetMenu() {
  showMenu.value = false
}

function toggleMenu() {
  showMenu.value = !showMenu.value
}

function startEdit() {
  editing.value = true
  resetMenu()
}

function stopEdit() {
  editing.value = false
  emit('update:description', localDescription.value)
}
</script>
