<template>
  <!-- Bakgrunds-overlay som stänger panelen när man klickar utanför -->
  <div class="fixed inset-0 bg-black/20 z-3" @click="close"></div>

  <!-- Själva sidopanelen -->
  <aside
    class="fixed top-0 right-0 h-full w-[500px] bg-white shadow-xl border border-gray-200
           overflow-y-auto transition-transform duration-300 z-3"
    :class="{ 'translate-x-0': open, 'translate-x-full': !open }"
    @click.stop
  >
    <!-- Header med titel och meny -->
    <div class="flex justify-between items-center px-4 py-3 border-b">
      <h2 class="font-semibold text-base">
        <span v-if="!editingTitle">
          {{ draftName }}
        </span>
        <input
          v-else
          v-model="draftName"
          type="text"
          class="border border-gray-300 px-2 py-1 rounded text-sm"
          @blur="stopEditTitle"
          @keyup.enter.prevent="stopEditTitle"
        />
      </h2>

      <div class="flex items-center gap-2">
        <!-- Meny-knapp (tre prickar) -->
        <div class="relative">
          <button
            class="text-lg h leading-none px-1"
            @click.stop="toggleTitleMenu"
          >
            ⋮
          </button>
          <div
            v-if="showTitleMenu"
            class="absolute right-0 mt-1 w-32 bg-white border border-gray-200 rounded shadow text-xs z-10"
          >
            <button
              class="block w-full text-left px-2 py-1 hover:bg-gray-100"
              @click="changeTitle"
            >
              Change title
            </button>
          </div>
        </div>

        <!-- Stäng-knapp -->
        <button class="text-lg h cursor-pointer" @click="close">x</button>
      </div>
    </div>

    <!-- Innehålls-sektioner -->
    <section class="p-4 space-y-5 text-sm">
      <!-- Tags sektion -->
      <RequirementTagsSection
        :tags="draftTags"
        @update:tags="updateTags"
      />
    </section>

    <!-- Footer med Delete och Save knappar -->
    <div class="px-4 py-3 border-t flex items-center justify-between">
      <!-- Delete button -->
      <button
        class="px-3 py-1 text-xs font-semibold rounded
               bg-red-600 text-white border border-red-700
               hover:bg-red-700 hover:border-red-800
               active:scale-95 active:bg-red-800
               transition transform"
        @click="openDeleteConfirm"
      >
        Delete
      </button>

      <!-- Save button -->
      <button
        class="px-3 py-1 text-xs font-semibold rounded
               bg-green-600 text-white border border-green-700
               hover:bg-green-700 hover:border-green-800
               active:scale-95 active:bg-green-800
               transition transform"
        @click="saveAllChanges"
      >
        Save all changes
      </button>
    </div>
  </aside>

  <!-- Bekräftelsedialog för delete -->
  <ConfirmDialog
    :open="showDeleteConfirm"
    title="Delete Product"
    :message="deleteMessage"
    warning="This action cannot be undone."
    confirmText="DELETE"
    cancelText="CANCEL"
    @confirm="handleDeleteConfirm"
    @cancel="showDeleteConfirm = false"
  />
</template>

<script setup>
import { onMounted, ref, watch, computed } from "vue";
import RequirementTagsSection from "./RequirementTagsSection.vue";
import ConfirmDialog from "./ConfirmDialog.vue";
import { useProductStore } from "../stores/product";
import { useTagsStore } from "../stores/tags";
import { productService } from "@/services/productService";

// Props som komponenten tar emot från förälder (Dashboard)
const props = defineProps({
  productId: {
    type: [String, Number],
    required: true,
  },
});

// Events som komponenten kan skicka till föräldern
const emit = defineEmits(["close", "error"]);

// Stores
const productStore = useProductStore();
const tagsStore = useTagsStore();

// State för UI
const open = ref(false);
const showTitleMenu = ref(false);
const editingTitle = ref(false);
const showDeleteConfirm = ref(false);

// State för draft-data (temporära ändringar innan man sparar)
const draftName = ref("");
const draftTags = ref("");

// Hämta produkten från store
const product = computed(() =>
  productStore.products.find(p => p.id === Number(props.productId))
);

const deleteMessage = computed(() => {
  return `Are you sure you want to delete:
'${draftName.value}'?`;
});

// När produkten ändras, uppdatera draft-data
watch(
  () => product.value,
  (prod) => {
    if (prod) {
      draftName.value = prod.title || "";
      draftTags.value = prod.tags || "";
    }
  },
  { immediate: true }
);

// Meny-funktioner
function toggleTitleMenu() {
  showTitleMenu.value = !showTitleMenu.value;
}

function changeTitle() {
  editingTitle.value = true;
  showTitleMenu.value = false;
}

function stopEditTitle() {
  editingTitle.value = false;
}

// Update-funktioner för sektioner
function updateTags(newTags) {
  draftTags.value = newTags;
}

// Spara alla ändringar
async function saveAllChanges() {
  if (!product.value) return;

  // Se till att tags finns i store
  const rawTagString = draftTags.value || "";
  const labels = rawTagString
    .split(",")
    .map((t) => t.trim())
    .filter(Boolean);

  for (const label of labels) {
    tagsStore.addTag(label);
  }

  const response = await productService.update(product.value.id, {
    "title": draftName.value
  });
  if (response instanceof Error) {
    // Hantera fel (t.ex. visa felmeddelande)
    emit('error', 'Failed: ' + response.response.data.title[0]);
    return;
  }
  close();
}

// Delete-funktioner
function openDeleteConfirm() {
  showDeleteConfirm.value = true;
}

async function handleDeleteConfirm() {
  showDeleteConfirm.value = false;

  if (!product.value) {
    close();
    return;
  }
  const response = await productService.delete(product.value.id);
  if (response instanceof Error) {
    emit('error', 'Failed: ' + response.response.data.title[0]);
    return;
  }
  close();
}

// Öppna/stäng panel med animation
onMounted(() => {
  requestAnimationFrame(() => {
    open.value = true;
  });
});

function close() {
  open.value = false;
  setTimeout(() => emit("close"), 300);
}
</script>
