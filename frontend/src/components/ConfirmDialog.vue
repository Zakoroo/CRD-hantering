<script setup>
defineProps({
  open: {
    type: Boolean,
    required: true
  },
  title: {
    type: String,
    default: 'Confirm'
  },
  message: {
    type: String,
    required: true
  },
  items: {
    type: Array,
    default: () => []
  },
  warning: {
    type: String,
    default: ''
  },
  confirmText: {
    type: String,
    default: 'Confirm'
  },
  cancelText: {
    type: String,
    default: 'Cancel'
  },
  variant: {
    type: String,
    default: 'danger',
    validator: (value) => ['danger', 'primary', 'success'].includes(value)
  }
})

const emit = defineEmits(['confirm', 'cancel'])

const handleConfirm = () => {
  emit('confirm')
}

const handleCancel = () => {
  emit('cancel')
}
</script>

<template>
  <div
    v-if="open"
    class="fixed inset-0 bg-black/50 z-50 flex items-center justify-center"
    @click="handleCancel"
  >
    <div
      class="bg-white rounded-lg shadow-2xl max-w-md w-full mx-4 overflow-hidden"
      @click.stop
    >
      <div class="px-6 py-4 border-b border-gray-200 flex justify-between items-center">
        <h3 class="text-lg font-semibold text-gray-900">{{ title }}</h3>
        <button
          @click="handleCancel"
          class="text-gray-400 hover:text-gray-600 text-2xl leading-none transition-colors"
          aria-label="Close"
        >
          ×
        </button>
      </div>

      <div class="px-6 py-4 space-y-4">
        <p class="text-sm text-gray-700 font-medium whitespace-pre-line">{{ message }}</p>

        <ul v-if="items.length > 0" class="space-y-2 max-h-48 overflow-y-auto">
          <li
            v-for="(item, index) in items"
            :key="index"
            class="flex items-start gap-2 text-sm text-gray-700"
          >
            <span class="text-gray-400">•</span>
            <span>{{ item }}</span>
          </li>
        </ul>

        <p v-if="warning" class="text-sm text-red-600 font-medium">{{ warning }}</p>
      </div>

      <div class="px-6 py-4 bg-gray-50 border-t border-gray-200 flex justify-between">
        <button
          @click="handleCancel"
          class="px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded hover:bg-gray-50 transition-colors"
        >
          {{ cancelText }}
        </button>
        <button
          @click="handleConfirm"
          class="px-4 py-2 text-sm font-medium text-white rounded transition-colors"
          :class="{
            'bg-red-600 hover:bg-red-700': variant === 'danger',
            'bg-blue-600 hover:bg-blue-700': variant === 'primary',
            'bg-green-600 hover:bg-green-700': variant === 'success'
          }"
        >
          {{ confirmText }}
        </button>
      </div>
    </div>
  </div>
</template>
