<script setup>
import { productService } from '@/services/productService'
import { useProductStore } from '@/stores/product'
import { useRequirementsStore } from '@/stores/requirements'
import { Checkbox } from 'primevue'
import { computed, onMounted, ref } from 'vue'

const emit = defineEmits(['select-product', 'error'])

const productStore = useProductStore()
const requirementsStore = useRequirementsStore()
const productsWithStatus = computed(() => productStore.getProductsWithStatus)
const showInput = ref(false)
const inputRef = ref(null)

onMounted(() => {
  productStore.fetchProducts()
})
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
  if(isChecked) requirementsStore.fetchRequirements(productId)
}

const selectProduct = (productId) => {
  emit('select-product', productId)
}

const toggleInput = () => {
  showInput.value = !showInput.value
  if (showInput.value) {
    setTimeout(() => document.getElementById('productInput')?.focus(), 50)
  }
}

const handleEnter = async (event) => {
  if (event.key === 'Enter') {
    const productName = inputRef.value.value
    if (productName.trim() === '') return
    const newProductTitle = productName
    showInput.value = false
    const response = await productService.create(newProductTitle)
    if ( response instanceof Error ) {
      emit('error', 'Failed: ' + response.response.data.title[0])
      return
    }
  }
}

const handleBlur = () => {
  if (inputRef.value) {
    inputRef.value.placeholder = ''
    inputRef.value.value = ''
  }
  showInput.value = false
}


</script>

<template>
  <div class="flex flex-col h-full">
    <div class="pl-4 gap-2 flex shadow-lg shadow-gray-300 relative z-2 border-b border-gray-200 bg-gray-50 text-xs font-semibold text-center">
      <button v-on:click="toggleInput" class="">
        <i
          class="pi pi-plus hover:bg-gray-100 hover:cursor-pointer rounded-sm"
          style="font-size: 10px"
        ></i>
      </button>
      <div class="py-2 border-gray-200 text-gray-700">PRODUCTS</div>
      <input
        v-if="showInput"
        ref="inputRef"
        id="productInput"
        type="text"
        placeholder="New Product"
        @blur="handleBlur"
        @keyup.enter="handleEnter"
        style="
          position: absolute;
          left: 110px;
          right: 5px;
          top: 50%;
          transform: translateY(-50%);
          height: 24px;
          padding: 0 8px;
          border: 1px solid #9ca3af;
          border-radius: 3px;
          font-size: 12px;
          font-weight: 400;
          background-color: white;
          color: #374151;
          outline: none;
        "
      />
    </div>
    <TransitionGroup
      name="product-list"
      tag="div"
      class="flex-1 overflow-auto"
      move-class="transition-transform duration-400 ease-in-out"
    >
      <div
        v-for="product in sortedProducts"
        :key="product.id"
        class="flex align-items-center border z-1 relative border-gray-200 bg-white px-3 py-2 text-xs shadow-sm hover:border-gray-400 text-gray-900"
      >
        <Checkbox
          :inputId="`prod_${product.id}`"
          :modelValue="product.checked"
          @update:modelValue="toggleSelection(product.id, $event)"
          :binary="true"
          class="mr-5"
        />
        <div
          class="flex-1 cursor-pointer hover:text-blue-600"
          @click="selectProduct(product.id)"
        >
          {{ product.title }}
        </div>
      </div>
    </TransitionGroup>
  </div>
</template>
