<template>
  <Transition name="fade">
    <div v-if="errorText" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/40 backdrop-blur-sm">
      <div class="bg-white rounded-xl shadow-2xl max-w-sm w-full border border-gray-200 overflow-hidden">
        
        <div class="bg-red-50 px-6 py-4 border-b border-red-100 flex items-center">
          <span class="text-red-600 mr-2">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
            </svg>
          </span>
          <h3 class="text-red-800 font-bold">Something went wrong</h3>
        </div>

        <div class="p-6">
          <p class="text-gray-600 text-sm leading-relaxed">
            {{ errorText }}
          </p>
        </div>

        <div class="p-4 bg-gray-50 text-right">
          <button 
            @click="$emit('close')"
            class="px-5 py-2 bg-gray-800 hover:bg-black text-white text-sm font-medium rounded-lg transition-all"
          >
            Dismiss
          </button>
        </div>
      </div>
    </div>
  </Transition>
</template>

<script setup>
defineProps({
  errorText: {
    type: String,
    default: ""
  }
});

defineEmits(['close']);
</script>

<style scoped>
.fade-enter-active, .fade-leave-active { transition: opacity 0.2s ease; }
.fade-enter-from, .fade-leave-to { opacity: 0; }
</style>