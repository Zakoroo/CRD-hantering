<template>
  <div>
    <div class="flex justify-between items-center">
      <h3 class="font-semibold mb-1">Attachments</h3>
    </div>

    <div class="flex flex-wrap gap-3">
      <div
        v-for="file in attachmentsList"
        :key="file"
        class="flex flex-col items-center text-xs cursor-pointer"
      >
        <div class="border p-2 rounded shadow-sm flex items-center gap-1">
          📄
          <span>{{ file }}</span>
          <button
            class="ml-1 text-[10px] leading-none"
            @click.stop="removeAttachment(file)"
          >
            X
          </button>
        </div>
      </div>

      <div v-if="!addingAttachment" class="flex items-center">
        <button
          class="flex items-center gap-1 px-2 py-1 border cursor-pointer border-dashed border-gray-300 rounded text-xs text-gray-600"
          @click="startAddAttachment"
        >
          + Add file
        </button>
      </div>

      <div
        v-else
        class="flex items-center gap-1"
      >
        <input
          v-model="newAttachment"
          type="text"
          class="border border-gray-300 px-2 py-1 rounded text-xs"
          placeholder="filename"
          @keyup.enter="confirmAddAttachment"
          @blur="cancelAddAttachment"
        />
        <button
          class="text-xs px-2 py-1 border border-gray-300 rounded"
          @mousedown.prevent="confirmAddAttachment"
        >
          Add
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from "vue";

const props = defineProps({
  attachments: {
    type: [String, Array, null],
    default: null,
  },
});

const emit = defineEmits(["update:attachments"]);

const addingAttachment = ref(false);
const newAttachment = ref("");

const attachmentsList = computed(() => {
  const raw = props.attachments;
  if (!raw) return [];
  if (Array.isArray(raw)) return raw;
  return String(raw)
    .split(",")
    .map((f) => f.trim())
    .filter(Boolean);
});

function startAddAttachment() {
  addingAttachment.value = true;
  newAttachment.value = "";
}

function confirmAddAttachment() {
  const value = newAttachment.value.trim();
  if (!value) {
    addingAttachment.value = false;
    return;
  }
  const list = [...attachmentsList.value, value];
  emit("update:attachments", list.join(", "));
  addingAttachment.value = false;
  newAttachment.value = "";
}

function cancelAddAttachment() {
  addingAttachment.value = false;
  newAttachment.value = "";
}

function removeAttachment(file) {
  const list = attachmentsList.value.filter((f) => f !== file);
  const result = list.length ? list.join(", ") : null;
  emit("update:attachments", result);
}
</script>
