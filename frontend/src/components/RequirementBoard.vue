<template>
  <div class="requirement-board-container">
    <div class="grid grid-cols-4 border border-gray-200 bg-gray-50 text-xs font-semibold text-center">
      <div class="py-2 border-r border-gray-200 text-gray-700">MUST</div>
      <div class="py-2 border-r border-gray-200 text-gray-700">SHOULD</div>
      <div class="py-2 border-r border-gray-200 text-gray-700">COULD</div>
      <div class="py-2 border-r border-gray-200 text-gray-700">ARCHITECTURE</div>
    </div>

    <div class="grid grid-cols-4 overflow-x-auto overflow-y-hidden flex-1">

        <div class="border-r border-gray-200 bg-gray-50">
            <ItemCard
            v-for="req in mustRequirements"
            :key="req.id"
            :requirement="req"
            @click="() => select(req)"
            />

        </div>

        <div class="border-r border-gray-200 bg-gray-50">
        <ItemCard
          v-for="req in shouldRequirements"
          :key="req.id"
          :requirement="req"
          @click="() => select(req)"
        />
        </div>

        <div class="border-r border-gray-200 bg-gray-50">
        <ItemCard
          v-for="req in couldRequirements"
          :key="req.id"
          :requirement="req"
          @click="() => select(req)"
        />
        </div>

        <div class="border-r border-gray-200 bg-gray-50">
        <ItemCard
          v-for="req in architectureRequirements"
          :key="req.id"
          :requirement="req"
          @click="() => select(req)"
        />
        </div>
    </div>
  </div>
</template>

<style scoped>
.requirement-board-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow: hidden;
}
</style>


<script setup>
import { computed } from "vue";
import ItemCard from "./ItemCard.vue";

const props = defineProps({
  requirements: {
    type: Array,
    default: () => [],
  }
});

const emit = defineEmits(["select-requirement"]);

const mustRequirements = computed(() =>
  props.requirements.filter((r) => r.importance === "MUST")
);
const shouldRequirements = computed(() =>
  props.requirements.filter((r) => r.importance === "SHOULD")
);
const couldRequirements = computed(() =>
  props.requirements.filter((r) => r.importance === "COULD")
);

const architectureRequirements = computed(() =>
  props.requirements.filter((r) => r.importance === "ARCHITECTURE")
);

function select(req) {
  emit("select-requirement", req);
}


</script>


