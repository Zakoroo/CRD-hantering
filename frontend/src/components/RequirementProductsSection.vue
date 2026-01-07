<template>
  <div>
    <div class="flex justify-between items-center">
      <h3 class="font-semibold mb-1">Products</h3>

      <div class="relative">
        <button
          class="text-lg leading-none px-1"
          @click.stop="toggleProductsMenu"
        >
          ...
        </button>

        <div
          v-if="showProductsMenu"
          class="absolute right-0 mt-1 w-40 bg-white border border-gray-200 rounded shadow text-xs z-10"
        >
          <button
            class="block w-full text-left px-2 py-1 hover:bg-gray-100"
            @click="startAddingProducts"
          >
            Add product
          </button>
        </div>
      </div>
    </div>

    <div v-if="linkedProducts.length" class="flex flex-wrap gap-2">
      <div
        v-for="p in linkedProducts"
        :key="p.id"
        class="px-2 py-1 rounded border border-gray-200 text-xs flex justify-between items-center"
      >
        <span>{{ p.title }}</span>
        <button
          class="text-[10px] leading-none ml-2"
          @click="$emit('remove-product', p.id)"
        >
          X
        </button>
      </div>
    </div>

    <p v-else class="text-xs text-gray-500 cursor-pointer" @click="startAddingProducts">
      No products are linked to this item yet.
    </p>

    <div
      v-if="addingProducts && availableProducts.length"
      class="mt-2 flex items-center gap-2 text-xs"
    >
      <select
        v-model="selectedProductId"
        class="border border-gray-300 px-2 py-1 rounded text-xs"
      >
        <option disabled value="">Select product</option>
        <option
          v-for="p in availableProducts"
          :key="p.id"
          :value="p.id"
        >
          {{ p.title }}
        </option>
      </select>

      <button
        class="px-2 py-1 rounded border border-gray-300 hover:bg-gray-50"
        @click="confirmAddProduct"
      >
        Add
      </button>

      <button
        class="px-2 py-1 rounded border border-gray-300 hover:bg-gray-50"
        @click="cancelAddProduct"
      >
        Cancel
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";

const props = defineProps({
  linkedProducts: { type: Array, default: () => [] },
  availableProducts: { type: Array, default: () => [] },
});

const emit = defineEmits(["add-product", "remove-product"]);

const showProductsMenu = ref(false);
const addingProducts = ref(false);
const selectedProductId = ref("");

function resetMenus() {
  showProductsMenu.value = false;
}

function toggleProductsMenu() {
  const prev = showProductsMenu.value;
  resetMenus();
  showProductsMenu.value = !prev;
}

function startAddingProducts() {
  addingProducts.value = true;
  selectedProductId.value = "";
  resetMenus();
}

function confirmAddProduct() {
  if (!selectedProductId.value) return;
  const id = Number(selectedProductId.value);
  selectedProductId.value = "";
  addingProducts.value = false;
  emit("add-product", id);
}

function cancelAddProduct() {
  addingProducts.value = false;
  selectedProductId.value = "";
}
</script>
