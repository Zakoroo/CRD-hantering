<template>
  <div class="w-full h-screen flex flex-col bg-gray-100">

    <NavBar @create-requirement="startCreateRequirement" @select-requirement="openRequirementDetail"/>

    <div class="flex flex-1 overflow-hidden">
      
      <div class="w-[250px] border-r border-gray-300 flex flex-col overflow-hidden">
        
        <div class="flex-1 min-h-0 ">
          <ProductList @select-product="handleProductSelect" @error="handleError"/>
        </div>

        <div class="flex-1 min-h-0 border-t border-gray-300 overflow-y-auto">
          <Tags />
        </div>
      </div>
      <Teleport to="body">
      <ErrorWindow 
        :error-text="errorMessage" 
        @close="errorMessage = ''" 
      />
      </Teleport>
      <div class="flex-1">
        <RequirementBoard
          @select-requirement="openRequirementDetail"
          @create-architecture="startCreateArchitecture"
        />
      </div>
    </div>

    <RequirementDetail
      v-if="isCreating || activeRequirementId !== null"
      :requirement-id="activeRequirementId"
      :is-creating="isCreating"
      :temporary-requirement="tempRequirement"
      @close="closeRequirementDetail"
      @created="finishCreateRequirement"
      @navigate-back="handleNavigateBack"
      @error="handleError"
      class=" relative -"
    />

    <ProductDetail
      v-if="activeProductId !== null"
      :product-id="activeProductId"
      @close="closeProductDetail"
      @error="handleError"
    />
  </div>
</template>

<script setup>
import { ref } from "vue";

import NavBar from "../components/NavBar.vue";
import ProductList from "../components/ProductList.vue";
import Tags from "../components/TagsList.vue";
import RequirementBoard from "../components/RequirementBoard.vue";
import RequirementDetail from "../components/RequirementDetail.vue";
import ProductDetail from "../components/ProductDetail.vue";
import { useNavigationStore } from "../stores/navigation";
import ErrorWindow from "@/components/ErrorWindow.vue";

const navigationStore = useNavigationStore();

const activeRequirementId = ref(null);
const activeProductId = ref(null);
const isCreating = ref(false);
const errorMessage = ref("");

const tempRequirement = ref({
  title: "",
  description: "",
  tags: "",
  attachments: null,
  importance: "MUST",
});

function openRequirementDetail(id) {
  isCreating.value = false;
  navigationStore.setHistory([{ type: 'requirement', id }]);
  activeRequirementId.value = id;
}

function closeRequirementDetail() {
  isCreating.value = false;
  activeRequirementId.value = null;
  navigationStore.clear();
}

function startCreateRequirement() {
  isCreating.value = true;
  activeRequirementId.value = null;

  tempRequirement.value = {
    title: "",
    description: "",
    tags: "",
    attachments: null,
    importance: "MUST",
  };
}

function finishCreateRequirement(newRequirementId) {
  isCreating.value = false;
  activeRequirementId.value = newRequirementId;
}


function startCreateArchitecture() {
  isCreating.value = true;
  activeRequirementId.value = null;


  tempRequirement.value = {
    importance: "ARCHITECTURE",
    title: "",
    description: "",
    tags: "",
    attachments: null,
  }

}

function handleProductSelect(productId) {
  navigationStore.setHistory([{ type: 'product', id: productId }]);
  activeProductId.value = productId;
}

function handleError(message) {
  errorMessage.value = message;
}

function closeProductDetail() {
  activeProductId.value = null;
  navigationStore.clear();
}

function handleNavigateBack(previousPanel) {
  if (previousPanel.type === 'requirement') {
    activeProductId.value = null;
    activeRequirementId.value = previousPanel.id;
  } else if (previousPanel.type === 'product') {
    activeRequirementId.value = null;
    activeProductId.value = previousPanel.id;
  }
}
</script>
