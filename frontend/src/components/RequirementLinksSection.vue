<template>
  <div v-if="!isArchitecture">
    <div class="flex justify-between items-center">
      <h3 class="font-semibold mb-1">Architectures</h3>

      <div class="relative">
        <button
          class="text-lg leading-none px-1"
          @click.stop="toggleArchitectureMenu"
        >
          ...
        </button>
        <div
          v-if="showArchitectureMenu"
          class="absolute right-0 mt-1 w-40 bg-white border border-gray-200 rounded shadow text-xs z-10"
        >
          <button
            class="block w-full text-left px-2 py-1 hover:bg-gray-100"
            @click="startAddArchitecture"
          >
            Add architecture
          </button>
        </div>
      </div>
    </div>

    <div v-if="linkedArchitectures.length" class="space-y-1">
      <div
        v-for="arch in linkedArchitectures"
        :key="arch.id"
        class="px-2 py-1 rounded border border-gray-200 text-xs flex justify-between items-center hover:bg-gray-50 transition-colors"
      >
        <span
          class="cursor-pointer flex-1 hover:text-blue-600 transition-colors"
          @click="$emit('navigate-to-architecture', arch.id)"
        >
          {{ arch.title }}
        </span>
        <button
          class="text-[10px] leading-none ml-2 hover:text-red-600"
          @click.stop="$emit('remove-architecture', arch.id)"
        >
          X
        </button>
      </div>
    </div>

    <p v-else class="text-xs text-gray-500 cursor-pointer" @click="startAddArchitecture">
      No architecture is linked to this requirement yet.
    </p>

    <div
      v-if="addingArchitecture && availableArchitectures.length"
      class="mt-2 flex items-center gap-2 text-xs"
    >
      <select
        v-model="selectedArchitectureId"
        class="border border-gray-300 px-2 py-1 rounded text-xs"
      >
        <option disabled value="">Select architecture</option>
        <option
          v-for="arch in availableArchitectures"
          :key="arch.id"
          :value="arch.id"
        >
          {{ arch.title }}
        </option>
      </select>
      <button
        class="px-2 py-1 border border-gray-300 rounded"
        @click="confirmAddArchitecture"
      >
        Add
      </button>
      <button
        class="px-2 py-1 text-gray-500"
        @click="cancelAddArchitecture"
      >
        Cancel
      </button>
    </div>
  </div>

  <div v-else>
    <div class="flex justify-between items-center">
      <h3 class="font-semibold mb-1">Requirements</h3>

      <div class="relative">
        <button
          class="text-lg leading-none px-1"
          @click.stop="toggleRequirementsMenu"
        >
          ...
        </button>
        <div
          v-if="showRequirementsMenu"
          class="absolute right-0 mt-1 w-40 bg-white border border-gray-200 rounded shadow text-xs z-10"
        >
          <button
            class="block w-full text-left px-2 py-1 hover:bg-gray-100"
            @click="startAddRequirement"
          >
            Add requirement
          </button>
        </div>
      </div>
    </div>

    <div v-if="props.linkedRequirements.length" class="space-y-1">
      <div
        v-for="req in props.linkedRequirements"
        :key="req.id"
        class="px-2 py-1 rounded border border-gray-200 text-xs flex justify-between items-center hover:bg-gray-50 transition-colors"
      >
        <span
          class="cursor-pointer flex-1 hover:text-blue-600 transition-colors"
          @click="$emit('navigate-to-requirement', req.id)"
        >
          {{ req.title }}
        </span>
        <button
          class="text-[10px] leading-none ml-2 hover:text-red-600"
          @click.stop="$emit('remove-requirement', req.id)"
        >
          ×
        </button>
      </div>
    </div>

    <p v-else class="text-xs text-gray-500 cursor-pointer" @click="startAddRequirement">
      No requirements are linked to this architecture yet.
    </p>

    <div
      v-if="addingRequirement && availableRequirements.length"
      class="mt-2 flex items-center gap-2 text-xs"
    >
      <select
        v-model="selectedRequirementId"
        class="border border-gray-300 px-2 py-1 rounded text-xs"
      >
        <option disabled value="">Select requirement</option>
        <option
          v-for="req in availableRequirements"
          :key="req.id"
          :value="req.id"
        >
          {{ req.title }}
        </option>
      </select>
      <button
        class="px-2 py-1 border border-gray-300 rounded"
        @click="confirmAddRequirement"
      >
        Add
      </button>
      <button
        class="px-2 py-1 text-gray-500"
        @click="cancelAddRequirement"
      >
        Cancel
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";

const props = defineProps({
  isArchitecture: {
    type: Boolean,
    required: true,
  },
  linkedArchitectures: {
    type: Array,
    default: () => [],
  },
  linkedRequirements: {
    type: Array,
    default: () => [],
  },
  availableArchitectures: {
    type: Array,
    default: () => [],
  },
  availableRequirements: {
    type: Array,
    default: () => [],
  },
});

const emit = defineEmits([
  "add-architecture",
  "remove-architecture",
  "add-requirement",
  "remove-requirement",
  "navigate-to-architecture",
  "navigate-to-requirement",
]);

const showArchitectureMenu = ref(false);
const showRequirementsMenu = ref(false);

const addingArchitecture = ref(false);
const selectedArchitectureId = ref("");

const addingRequirement = ref(false);
const selectedRequirementId = ref("");

function resetMenus() {
  showArchitectureMenu.value = false;
  showRequirementsMenu.value = false;
}

function toggleArchitectureMenu() {
  const prev = showArchitectureMenu.value;
  resetMenus();
  showArchitectureMenu.value = !prev;
}

function toggleRequirementsMenu() {
  const prev = showRequirementsMenu.value;
  resetMenus();
  showRequirementsMenu.value = !prev;
}

function startAddArchitecture() {
  addingArchitecture.value = true;
  selectedArchitectureId.value = "";
  resetMenus();
}

function confirmAddArchitecture() {
  if (!selectedArchitectureId.value) {
    addingArchitecture.value = false;
    return;
  }

  emit("add-architecture", Number(selectedArchitectureId.value));

  addingArchitecture.value = false;
  selectedArchitectureId.value = "";
}

function cancelAddArchitecture() {
  addingArchitecture.value = false;
  selectedArchitectureId.value = "";
}

function startAddRequirement() {
  addingRequirement.value = true;
  selectedRequirementId.value = "";
  resetMenus();
}

function confirmAddRequirement() {
  if (!selectedRequirementId.value) {
    addingRequirement.value = false;
    return;
  }
  emit("add-requirement", selectedRequirementId.value);

  addingRequirement.value = false;
  selectedRequirementId.value = "";
}

function cancelAddRequirement() {
  addingRequirement.value = false;
  selectedRequirementId.value = "";
}
</script>
