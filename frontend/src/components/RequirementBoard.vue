<template>
  <div class="flex flex-col h-full">
    <div
      class="grid grid-cols-4 border-b border-gray-200 bg-gray-50
             text-xs font-semibold text-center relative z-2 shadow-lg shadow-gray-300"
    >
      <div class="py-2 border-r border-gray-200">MUST</div>
      <div class="py-2 border-r border-gray-200">SHOULD</div>
      <div class="py-2 border-r border-gray-200">COULD</div>

      <div class="py-2 relative">
        <span>ARCHITECTURE</span>

        <button
          type="button"
          class="absolute left-2 top-1/2 -translate-y-1/2
                text-gray-500 hover:text-gray-800
                text-[10px]"
          @click.stop="$emit('create-architecture')"
        >
          <i class="pi pi-plus"></i>
        </button>
      </div>
    </div>

    <div class="grid grid-cols-4 flex-1 overflow-hidden">
    <div class="col-span-3 border-r border-gray-200 bg-gray-50 h-full overflow-y-auto">
      <div class="grid grid-cols-3 h-full">
        <div class="border-r border-gray-200 bg-gray-50 h-full">
          <div
            v-for="row in rows"
            :key="row.groupId + '-must'"
            class="border-b border-gray-200 min-h-[81px] flex items-stretch"
          >
            <ItemCard
              v-if="row.must"
              :requirement="row.must"
              class="w-full"
              @click="$emit('select-requirement', row.must.id)"
            />
          </div>
        </div>

        <div class="border-r border-gray-200 bg-gray-50 h-full">
          <div
            v-for="row in rows"
            :key="row.groupId + '-should'"
            class="border-b border-gray-200 min-h-[81px] flex items-stretch"
          >
            <ItemCard
              v-if="row.should"
              :requirement="row.should"
              class="w-full"
              @click="$emit('select-requirement', row.should.id)"
            />
          </div>
        </div>

        <div class="border-r border-gray-200 bg-gray-50 h-full">
          <div
            v-for="row in rows"
            :key="row.groupId + '-could'"
            class="border-b border-gray-200 min-h-[81px] flex items-stretch"
          >
            <ItemCard
              v-if="row.could"
              :requirement="row.could"
              class="w-full"
              @click="$emit('select-requirement', row.could.id)"
            />
          </div>
        </div>
      </div>
    </div>

    <div class="bg-gray-50 h-full overflow-y-auto">
      <div
        v-for="req in architectureRequirements"
        :key="req.id"
        class="border-b border-gray-200 min-h-[81px] flex items-stretch"
      >
        <ItemCard
          :requirement="req"
          class="w-full"
          @click="$emit('select-requirement', req.id)"
        />
      </div>
    </div>
  </div>
  </div>
</template>

<script setup>
import { computed } from "vue";
import ItemCard from "./ItemCard.vue";
import { useRequirementsStore } from "../stores/requirements";
import { useProductStore } from "../stores/product";
import { useTagsStore } from "../stores/tags"; 

const requirementsStore = useRequirementsStore();
const productStore = useProductStore();
const tagsStore = useTagsStore(); 

const selectedProductIds = computed(() => {
  const selected = productStore.getSelectedProducts;
  if (!Array.isArray(selected)) return [];
  return selected.map((p) => p.id);
});

const hasProductFilter = computed(() => selectedProductIds.value.length > 0);

function matchesProducts(req) {
  if (!hasProductFilter.value) return true;

  const ids = req?.productIds;
  if (!Array.isArray(ids) || ids.length === 0) return false;

  return ids.some((id) => selectedProductIds.value.includes(id));
}


const activeTagLabels = computed(() => {
  const list = tagsStore.allTags;
  if (!Array.isArray(list)) return [];
  return list.map(t => String(t?.label ?? "").trim()).filter(Boolean);
});
const hasTagFilter = computed(() => activeTagLabels.value.length > 0);

function getEntityTagLabels(entity) {
  const raw = entity?.tags;

  if (Array.isArray(raw)) return raw.map(x => String(x).trim()).filter(Boolean);
  if (typeof raw === "string") {
    return raw.split(",").map(t => t.trim()).filter(Boolean);
  }
  return [];
}

function matchesTags(entity) {
  if (!hasTagFilter.value) return true;

  const labels = getEntityTagLabels(entity);
  if (labels.length === 0) return false;

  return activeTagLabels.value.some(tag =>
    labels.some(l => l.toLowerCase() === tag.toLowerCase())
  );
}

const rows = computed(() => {
  const map = new Map();

  for (const req of requirementsStore.requirements) {
    if (req.importance === "ARCHITECTURE") continue;

    if (!matchesProducts(req)) continue;

    if (hasProductFilter.value && !matchesTags(req)) continue;

    if (!map.has(req.groupId)) {
      map.set(req.groupId, {
        groupId: req.groupId,
        must: null,
        should: null,
        could: null,
      });
    }

    const row = map.get(req.groupId);

    if (req.importance === "MUST") row.must = req;
    if (req.importance === "SHOULD") row.should = req;
    if (req.importance === "COULD") row.could = req;
  }

  return Array.from(map.values()).sort((a, b) => a.groupId - b.groupId);
});

const architectureRequirements = computed(() => {
  const archs = requirementsStore.requirements.filter(
    (r) => r.importance === "ARCHITECTURE"
  );

  if (!hasProductFilter.value) return archs;

  return archs.filter((arch) => {
    const linkedReqs =
      requirementsStore.getLinkedRequirementsForArchitecture?.(arch.id) || [];

    const productOk =
      matchesProducts(arch) || linkedReqs.some((r) => matchesProducts(r));

    if (!productOk) return false;

    if (!hasTagFilter.value) return true;

    return matchesTags(arch) || linkedReqs.some((r) => matchesTags(r));
  });
});
</script>
