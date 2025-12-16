<!-- Javascript/Logic/PrimeVueImport -->
<script setup>
import Button from 'primevue/button'
import { AutoComplete, Chip } from 'primevue'
import { computed, nextTick, ref } from 'vue'
import { useProductStore } from '@/stores/product'
import { useTagsStore } from '@/stores/tags'
import { useRequirementsStore } from '@/stores/requirements'
import ItemCard from './ItemCard.vue'

const emit = defineEmits(['create-requirement', 'select-requirement'])

const tagsStore = useTagsStore()
const productStore = useProductStore()
const requirementsStore = useRequirementsStore()
const products = computed(() => productStore.products)
const selectedProductIds = computed(() => productStore.selectedProductIds)
const notSelectedProducts = computed(() =>
  products.value.filter((p) => !selectedProductIds.value.includes(p.id)),
) 

const searchTerms = computed(() => [
  { name: 'Tags', list: tagsStore.allTags },
  { name: 'Products', list: notSelectedProducts.value},
  { name: 'Architectures', list: requirementsStore.architectures },
  {
    name: 'MUST',
    list: requirementsStore.nonArchitectureRequirements.filter((r) => r.importance === 'MUST'),
  },
  {
    name: 'SHOULD',
    list: requirementsStore.nonArchitectureRequirements.filter((r) => r.importance === 'SHOULD'),
  },
  {
    name: 'COULD',
    list: requirementsStore.nonArchitectureRequirements.filter((r) => r.importance === 'COULD'),
  },
])

const showRequirementDetail = ref(false)
const filteredTerms = ref([])
const selectedItem = ref(null)
const activeTerm = ref(null)

const placeholderText = ref('Search')

const search = (event) => {
  let query = event.query.toLowerCase().trim()
  let suggestions = []

  if (!query || query.length < 1) {
    suggestions = []
  } else {
    if (activeTerm.value == null)
      suggestions = searchTerms.value
        .filter((item) => item.name.toLowerCase().startsWith(query))
        .map((item) => item.name)
    else
      suggestions = searchTerms.value
        .filter((item) => item.name == activeTerm.value)
        .pop()
        ?.list.filter((item) =>
          item.description
            ? (item.description.toLowerCase().includes(query) ||
                item.title.toLowerCase().includes(query))
            : item.name
              ? item.name.toLowerCase().includes(query)
              : item.label.toLowerCase().includes(query),
        )
  }
  if (suggestions.length<1 && activeTerm.value == null) suggestions = searchTerms.value.map((item) => item.name)
  filteredTerms.value = suggestions
}
const pickTerm = (event) => {
  const selectedTerm = event.value

  if (selectedTerm && activeTerm.value == null) {
    activeTerm.value = selectedTerm
    placeholderText.value = `Search in "${selectedTerm}"`
    if (
      selectedTerm === 'MUST' ||
      selectedTerm === 'SHOULD' ||
      selectedTerm === 'COULD' ||
      selectedTerm === 'Architectures'
    ) {
      showRequirementDetail.value = true
    } else {
      showRequirementDetail.value = false
    }
  } else if (selectedTerm && activeTerm.value != null) {
    // Show requirement detail view
    if (
      activeTerm.value === 'MUST' ||
      activeTerm.value === 'SHOULD' ||
      activeTerm.value === 'COULD' ||
      activeTerm.value === 'Architectures'
    ) {
      emit('select-requirement', selectedTerm.id)
    } else if (activeTerm.value === 'Tags') {
      // Tags selected - do nothing for now
    } else if (activeTerm.value === 'Products') {
      productStore.toggleProductSelection(selectedTerm.id, true)
    }
  }

  nextTick(() => {
    selectedItem.value = null 
  })
}

// 2. Function to remove a chip/term
const removeTerm = () => {
  activeTerm.value = null
  placeholderText.value = 'Search'
  showRequirementDetail.value = false
}
const handleRemoveTerm = (event) => {
  if (event.key === 'Backspace' && !selectedItem.value && activeTerm.value) {
    removeTerm()
  }
}
</script>

<!-- HTML/markup -->
<template>
  <header class="bg-white border-b border-gray-200 px-6 py-2 flex items-center gap-6">
    <div class="shrink-0">
      <h1 class="text-gray-900 text-xl font-bold m-0">CRD Management</h1>
    </div>

    <div class="shrink-0">
      <Button
        label="Requirement +"
        class="add-requirement-btn"
        @click="emit('create-requirement')"
      />
    </div>
    <div id="source-div" class="flex flex-wrap items-center pl-2 border w-full rounded-lg border-gray-300
           focus-within:border-gray-500 focus-within:ring-2 focus-within:ring-gray-200">
      <i class="pi pi-search text-gray-500 absolute "></i>
      <div class="ml-4 flex flex-row items-center w-full">
      <Chip
        v-if="activeTerm"
        :label="activeTerm"
        removable
        @remove="removeTerm"
        class="bg-indigo-100 text-indigo-700 h-8 ml-3"
      />

      <AutoComplete
        v-model="selectedItem"
        forceSelection
        completeOnFocus
        :suggestions="filteredTerms"
        @complete="search"
        @item-select="pickTerm"
        :placeholder="placeholderText"
        class="grow border-0 w-full"
        panel-class="max-h-[80%] overflow-y-scroll"
        input-class="w-full"
        input-style="border: none;"
        scroll-height="max"
        @keydown="handleRemoveTerm"
        
      >
        <template #option="slotProps">
          <div v-if="!showRequirementDetail">
            <span class="font-medium text-lg">{{
              slotProps.option.name || slotProps.option.label || slotProps.option
            }}</span>
          </div>
          <div v-else class="w-full">
            <ItemCard :requirement="slotProps.option" />
          </div>
        </template>
        <template #header>
          <div v-if="!activeTerm" class="font-medium px-3 py-2">Search in</div>
        </template>
      </AutoComplete>
      </div>
    </div>

    <div class="shrink-0">
      <div class="flex items-center gap-2 button-group">
        <Button icon="pi pi-th" text aria-label="Grid view" />
        <Button icon="pi pi-table" text aria-label="Table view" />
        <Button icon="pi pi-stop" text aria-label="Square view" />
        <Button icon="pi pi-trash" text aria-label="Delete" />
      </div>
    </div>
  </header>
</template>

<!-- CSS -->
<style scoped>
deep .p-autocomplete-list-container {
    /* CRITICAL: Overrides the inline style */
    height: 100% !important; 
    
    /* Ensure no scrollbar appears internally */
    overflow-y: visible !important;
}

header {
  width: 100%;
  box-sizing: border-box;
}

.button-group :deep(.p-button) {
  padding: 0.5rem;
  width: 2.25rem;
  height: 2.25rem;
  border: 1.5px solid #d1d5db !important;
  background-color: white !important;
  transition: all 0.2s ease;
  border-radius: 1rem !important;
}

.button-group :deep(.p-button:hover) {
  background-color: #f3f4f6 !important;
  border-color: #9ca3af !important;
  transform: translateY(-1px);
}

.button-group :deep(.p-button .p-button-icon) {
  font-size: 1rem;
  color: #374151;
}
</style>

<style>
/* Global styles for requirement button - unscoped to override PrimeVue */
.add-requirement-btn.p-button {
  background: #10b981 !important;
  border: none !important;
  padding: 0.5rem 1rem !important;
  font-size: 0.9rem !important;
  font-weight: 500 !important;
  color: white !important;
  border-radius: 0.5rem !important;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1) !important;
  transition: all 0.2s ease !important;
  height: 2rem !important;
}

.add-requirement-btn.p-button:hover {
  background: #059669 !important;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.15) !important;
}

.add-requirement-btn.p-button:active {
  background: #047857 !important;
}
</style>
