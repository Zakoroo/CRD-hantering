<template>
  <article
    class="border border-gray-200 bg-white px-3 py-3 text-xs shadow-sm cursor-pointer hover:border-gray-400 h-20"
  >
    <h3 class="font-semibold mb-1 line-clamp-1">
      {{ requirement.title }}
    </h3>

    <p class="text-gray-600 line-clamp-2">
      {{ requirement.description }}
    </p>
  </article>
</template>

<script setup>
const props = defineProps({
  requirement: {
    type: Object,
    required: true,
  },
});
</script>

<style scoped>
.line-clamp-1 {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.line-clamp-2 {
  overflow: hidden;
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 2;
}
</style>
