
<template> 

    <div class ="grid grid-cols-4  border border-gray-200 bg-gray-50 text-xs font-semibold text-center">
        <div class =" py-2 border-r border-gray-200 ">MUST</div>
        <div class =" py-2 border-r border-gray-200">SHOULD</div>
        <div class =" py-2 border-r border-gray-200">COULD</div>
        <div class =" py-2 border-r border-gray-200">ARCHITECTURE</div>
    </div>

    <div class="grid grid-cols-4 overflow-x-auto overflow-y-hidden h-full">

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

</template>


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


