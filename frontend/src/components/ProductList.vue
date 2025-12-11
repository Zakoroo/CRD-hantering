<script setup>
import { useProductStore } from '@/stores/product'
import { Checkbox } from 'primevue'
import { computed, onMounted } from 'vue'
const productStore = useProductStore()
const productsWithStatus = computed(() => productStore.getProductsWithStatus)

const sortedProducts = computed(() => {
  const listCopy = [...productsWithStatus.value]

  return listCopy.sort((a, b) => {
    if (a.checked === false && b.checked === true) return 1

    if (a.checked === true && b.checked === false) return -1
    return 0
  })
})

const toggleSelection = (productId, isChecked) => {
  productStore.toggleProductSelection(productId, isChecked)
}

 // TODO: remove and use products fetched from backend
//Test to initialize products
onMounted(() => {
  if(productStore.products.length > 0) return
  const productsList = []
  for (let i = 1; i <= 100; i++) {
    const productName = `Product Item ${i}`

    productsList.push({
      id: i,
      name: productName,
    })
  }
  productStore.setProducts(productsList)
})
</script>

<template>
  
    <div class="border border-gray-200 bg-gray-50 text-xs font-semibold text-center">
      <div class="py-2 border-r border-gray-200 text-gray-700">PRODUCTS</div>
    </div>
    <div class="h-full overflow-auto">
      <div
        v-for="product in sortedProducts"
        :key="product.id"
        class="flex align-items-center border border-gray-200 bg-white px-3 py-2 text-xs shadow-sm hover:border-gray-400 text-gray-900"
      >
        <Checkbox
          :inputId="`prod_${product.id}`"
          :modelValue="product.checked"
          @update:modelValue="toggleSelection(product.id, $event)"
          :binary="true"
          class="mr-5"
        />
        <label :for="`prod_${product.id}`">
          {{ product.name }}
        </label>
      </div>
    </div>

</template>
