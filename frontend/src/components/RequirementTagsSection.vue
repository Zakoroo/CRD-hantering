<template>
  <div>
    <div class="flex justify-between items-center">
      <h3 class="font-semibold mb-1">Tags</h3>
    </div>

    <div class="flex flex-wrap gap-2">

      <div
        v-for="tag in tagChips"
        :key="tag.label"
        class="tag-badge"
        :style="{
          backgroundColor: getTagColors(tag.color).bg,
          color: getTagColors(tag.color).text
        }"
      >
        <span class="tag-label">{{ tag.label }}</span>
        <button
          class="tag-remove"
          @click="removeTag(tag.label)"
          aria-label="Remove tag"
        >
          <i class="pi pi-times"></i>
        </button>
      </div>

      <button
        v-if="!addingTag"
        class="inline-flex items-center gap-1 px-2 py-1 rounded border cursor-pointer border-dashed border-gray-300 text-xs text-gray-600"
        @click="startAddTag"
      >
        + Add tag
      </button>

      <div
        v-else
        class="inline-flex items-center gap-1"
      >
        <input
          v-model="newTag"
          type="text"
          class="border border-gray-300 px-2 py-1 rounded text-xs"
          placeholder="tag name"
          @keyup.enter="confirmAddTag"
          @blur="cancelAddTag"
        />
        <button
          class="text-xs px-2 py-1 border border-gray-300 rounded"
          @mousedown.prevent="confirmAddTag"
        >
          Add
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from "vue";
import { useTagsStore } from "../stores/tags";

const props = defineProps({
  tags: {
    type: String,
    default: "",
  },
});

const emit = defineEmits(["update:tags"]);

const tagsStore = useTagsStore();

const addingTag = ref(false);
const newTag = ref("");

const tagsList = computed(() => {
  const raw = props.tags || "";
  return raw
    .split(",")
    .map((t) => t.trim())
    .filter(Boolean);
});

const tagChips = computed(() => {
  return tagsList.value.map((label) => {
    const storeTag = tagsStore.allKnownTags.find(
      (t) => t.label.toLowerCase() === label.toLowerCase()
    );
    return {
      label,
      color: storeTag?.color ?? null,
    };
  });
});

const getTagColors = (colorName) => {
  if (!colorName) {
    return {
      bg: "#e5e7eb",
      text: "#111827",
    };
  }
  return tagsStore.getTagColors(colorName);
};

function startAddTag() {
  addingTag.value = true;
  newTag.value = "";
}

function confirmAddTag() {
  const value = newTag.value.trim();
  if (!value) {
    addingTag.value = false;
    return;
  }

  const labels = [...tagsList.value];
  if (!labels.includes(value)) {
    labels.push(value);
  }

  emit("update:tags", labels.join(", "));

  addingTag.value = false;
  newTag.value = "";
}

function cancelAddTag() {
  addingTag.value = false;
  newTag.value = "";
}

function removeTag(label) {
  const filtered = tagsList.value.filter(
    (t) => t.toLowerCase() !== label.toLowerCase()
  );
  emit("update:tags", filtered.join(", "));
}
</script>

<style scoped>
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
