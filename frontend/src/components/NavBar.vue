<!-- Javascript/Logic/PrimeVueImport --> 
<script setup>
import InputText from 'primevue/inputtext';
import Button from 'primevue/button';

const emit = defineEmits(["create-requirement"]);
</script>

<!-- HTML/markup -->
<template>
    <header class="bg-white border-b border-gray-200 px-6 py-2 flex items-center gap-6">
        <div class="flex-shrink-0">
            <h1 class="text-gray-900 text-xl font-bold m-0">CRD Management</h1>
        </div>

        <div class="flex-shrink-0">
            <Button label="Requirement +" 
                    class="add-requirement-btn"
                    @click="emit('create-requirement')"
            />
        </div>

        <div class="flex-1 flex justify-center">
            <div class="relative search-container w-full max-w-5xl">
                <i class="pi pi-search absolute left-3 top-1/2 -translate-y-1/2 text-gray-500 text-sm"></i>
                <InputText placeholder="Search" class="search-input"/>
            </div>
        </div>

        <div class="flex-shrink-0">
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
header {
  width: 100%;
  box-sizing: border-box;
}

.search-input {
  width: 100%;
  padding-left: 2.5rem;
  background-color: white;
  border: 2px solid rgb(181, 177, 177) !important;
  border-radius: 2rem;
  height: 2rem;
  color: #1f2937;
}

.search-input:focus {
  border-color: #1f2937 !important;
  outline: none;
  box-shadow: 0 0 0 3px rgba(55, 65, 81, 0.1);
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