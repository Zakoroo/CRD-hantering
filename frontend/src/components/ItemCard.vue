<template>
    <article 
        class="border border-gray-200 bg-white px-3 py-2 text-xs shadow-sm cursor-pointer hover:border-gray-400">

        <h3 class="font-semibold mb-1 text-gray-900">
            {{ requirement.title }}
        </h3>
        <p class="text-gray-600">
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