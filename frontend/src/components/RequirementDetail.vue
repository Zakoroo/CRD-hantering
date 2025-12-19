<template>
  <div class="fixed inset-0 bg-black/20 z-3" @click="close"></div>

  <aside
    class="fixed top-0 right-0 h-full w-[500px] bg-white shadow-xl border border-gray-200
           overflow-y-auto transition-transform duration-300 z-3"
    :class="{ 'translate-x-0': open, 'translate-x-full': !open }"
    @click.stop
  >
    <div class="flex justify-between items-center px-4 py-3 border-b">
      <div class="flex items-center gap-3">
        <button
          v-if="navigationStore.canGoBack"
          @click="goBack"
          class="text-3xl font-medium text-gray-600 hover:text-gray-900 transition-colors cursor-pointer leading-none -mt-1"
          title="Gå tillbaka"
        >
          ‹
        </button>

        <h2 class="font-semibold text-base">
          <span v-if="!editingTitle">
            {{ draftTitle }}
          </span>
          <input
            v-else
            v-model="draftTitle"
            type="text"
            class="border border-gray-300 px-2 py-1 rounded text-sm"
            @blur="stopEditTitle"
            @keyup.enter.prevent="stopEditTitle"
          />
        </h2>
      </div>

      <div class="flex items-center gap-2">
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

        <button class="text-lg h cursor-pointer" @click="close">x</button>
      </div>
    </div>

    <div
      v-if="!isArchitecture"
      class="flex gap-6 px-4 pt-3 border-b text-xs font-semibold"
    >
      <button
        v-for="tab in tabs"
        :key="tab"
        class="pb-2 border-b-2 transition-colors"
        :class="[
          activeImportance === tab
            ? 'border-blue-500 text-blue-600'
            : 'border-transparent font-semibold hover:text-gray-700 cursor-pointer'
        ]"
        @click="setTab(tab)"
      >
        {{ tab }}
      </button>
    </div>

    <section class="p-4 space-y-5 text-sm">
      <RequirementDescriptionSection
        :description="draftDescription"
        @update:description="updateDescription"
      />

      <RequirementTagsSection
        :tags="draftTags"
        @update:tags="updateTags"
      />

      <RequirementProductsSection
        :linked-products="linkedProducts"
        :available-products="availableProducts"
        @add-product="addProduct"
        @remove-product="removeProduct"
      />

      <RequirementAttachmentsSection
        :attachments="draftAttachments"
        @update:attachments="updateAttachments"
      />

      <RequirementLinksSection
        :is-architecture="isArchitecture"
        :linked-architectures="linkedArchitectures"
        :linked-requirements="linkedRequirements"
        :available-architectures="availableArchitectures"
        :available-requirements="availableRequirements"
        @add-architecture="addArchitecture"
        @remove-architecture="removeArchitecture"
        @add-requirement="addRequirement"
        @remove-requirement="removeRequirement"
        @navigate-to-architecture="navigateToArchitecture"
        @navigate-to-requirement="navigateToRequirement"
      />
    </section>

    <div v-if="isArchitecture" class="space-y-3 text-xs text-gray-600">
      <!-- uppdatera arkitektur senare här när klar med requirements :) -->
    </div>

    <div v-else class="grid grid-cols-2 gap-4 text-xs text-gray-600">
      <!-- uppdatera MUST SHOULD COULD med något speciellt :) -->
    </div>

    <div class="px-4 py-3 border-t flex items-center" :class="canDelete ? 'justify-between' : 'justify-end'">
      <!-- delete button - visas bara om det finns något att ta bort -->
      <button
        v-if="canDelete"
        class="px-3 py-1 text-xs font-semibold rounded
               bg-red-600 text-white border border-red-700
               hover:bg-red-700 hover:border-red-800
               active:scale-95 active:bg-red-800
               transition transform"
        @click="openDeleteConfirm"
      >
        Delete
      </button>

      <!-- Save button-->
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
    :title="isArchitecture ? 'Delete Architecture' : 'Delete Requirement'"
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

import RequirementDescriptionSection from "./RequirementDescriptionSection.vue";
import RequirementTagsSection from "./RequirementTagsSection.vue";
import RequirementAttachmentsSection from "./RequirementAttachmentsSection.vue";
import RequirementLinksSection from "./RequirementLinksSection.vue";
import RequirementProductsSection from "./RequirementProductsSection.vue";
import ConfirmDialog from "./ConfirmDialog.vue";

import { useRequirementsStore } from "../stores/requirements";
import { useTagsStore } from "../stores/tags";
import { useProductStore } from "../stores/product";
import { useNavigationStore } from "../stores/navigation";

const props = defineProps({
  requirementId: {
    type: [String, Number],
    required: false,
  },
  isCreating: {
    type: Boolean,
    default: false,
  },
  temporaryRequirement: {
    type: Object,
    default: () => ({}),
  },
});

const emit = defineEmits(["close", "created", "navigate-back"]);

const requirementsStore = useRequirementsStore();
const tagsStore = useTagsStore();
const productStore = useProductStore();
const navigationStore = useNavigationStore();

const open = ref(false);
const tabs = ["MUST", "SHOULD", "COULD"];

const showTitleMenu = ref(false);
const editingTitle = ref(false);

// State för delete-bekräftelse dialog
const showDeleteConfirm = ref(false);

const activeImportance = ref("MUST");

const draftTitle = ref("");
const draftDescription = ref("");
const draftTags = ref("");
const draftAttachments = ref(null);
const draftProductIds = ref([]);

const draftLinkedArchitectureIds = ref([]);
const draftLinkedRequirementIds = ref([]);

const baseRequirement = computed(() =>
  props.requirementId != null
    ? requirementsStore.getById(props.requirementId)
    : null
);

const isArchitecture = computed(
  () =>
    !props.isCreating &&
    baseRequirement.value?.importance === "ARCHITECTURE"
);

// Delete meddelande med radbrytning
const deleteMessage = computed(() => {
  return `Are you sure you want to delete:
'${draftTitle.value}'?`;
});

const makeMissingRequirement = (groupId) => ({
  id: null,
  groupId: groupId ?? null,
  importance: activeImportance.value,
  title: "",
  description: "",
  attachments: null,
  tags: "",
  architectureIds: [],
  productIds: [],
});

const currentRequirement = computed(() => {
  if (props.isCreating) return null;

  if (!baseRequirement.value) return makeMissingRequirement(null);

  if (isArchitecture.value) return baseRequirement.value;

  const groupId = baseRequirement.value.groupId;

  const match = requirementsStore.requirements.find(
    (r) => r.groupId === groupId && r.importance === activeImportance.value
  );

  return match || makeMissingRequirement(groupId);
});

watch(
  () => baseRequirement.value,
  (newReq) => {
    if (props.isCreating) return;

    if (newReq && newReq.importance && newReq.importance !== "ARCHITECTURE") {
      activeImportance.value = newReq.importance;
    }
  },
  { immediate: true }
);

watch(
  () => currentRequirement.value,
  (req) => {
    if (props.isCreating) {
      draftTitle.value = props.temporaryRequirement.title ?? "";
      draftDescription.value = props.temporaryRequirement.description ?? "";
      draftTags.value = props.temporaryRequirement.tags ?? "";
      draftAttachments.value = props.temporaryRequirement.attachments ?? null;

      draftLinkedArchitectureIds.value =
        props.temporaryRequirement.architectureIds?.slice() ?? [];
      draftLinkedRequirementIds.value =
        props.temporaryRequirement.linkedRequirementIds?.slice() ?? [];

      draftProductIds.value =
        props.temporaryRequirement.productIds?.slice() ?? [];

      return;
    }

    if (!req) {
      draftTitle.value = "";
      draftDescription.value = "";
      draftTags.value = "";
      draftAttachments.value = null;

      draftLinkedArchitectureIds.value = [];
      draftLinkedRequirementIds.value = [];
      draftProductIds.value = [];

      return;
    }

    draftTitle.value = req.title ?? "";
    draftDescription.value = req.description ?? "";
    draftTags.value = req.tags ?? "";
    draftAttachments.value = req.attachments ?? null;
    draftProductIds.value = Array.isArray(req.productIds) ? req.productIds.slice() : [];

    if (!isArchitecture.value && req.id) {
      const linked = requirementsStore.getLinkedArchitecturesForRequirement(req.id);
      draftLinkedArchitectureIds.value = linked.map((a) => a.id);
    } else if (!isArchitecture.value) {
      draftLinkedArchitectureIds.value = [];
    }
  },
  { immediate: true }
);

watch(
  () => baseRequirement.value,
  (req) => {
    if (props.isCreating) return;

    if (isArchitecture.value && req && req.id) {
      const linkedReqs =
        requirementsStore.getLinkedRequirementsForArchitecture(req.id);
      draftLinkedRequirementIds.value = linkedReqs.map((r) => r.id);
    } else if (isArchitecture.value) {
      draftLinkedRequirementIds.value = [];
    }
  },
  { immediate: true }
);

const linkedArchitectures = computed(() => {
  if (isArchitecture.value) return [];
  const allArchs = requirementsStore.architectures || [];
  return allArchs.filter((a) => draftLinkedArchitectureIds.value.includes(a.id));
});

const availableArchitectures = computed(() => {
  if (isArchitecture.value) return [];
  const allArchs = requirementsStore.architectures || [];
  return allArchs.filter((a) => !draftLinkedArchitectureIds.value.includes(a.id));
});

const linkedRequirements = computed(() => {
  if (!isArchitecture.value || !baseRequirement.value?.id) return [];
  const allReqs = requirementsStore.nonArchitectureRequirements || [];
  return allReqs.filter((r) => draftLinkedRequirementIds.value.includes(r.id));
});

const availableRequirements = computed(() => {
  if (!isArchitecture.value || !baseRequirement.value?.id) return [];
  const allReqs = requirementsStore.nonArchitectureRequirements || [];
  return allReqs.filter((r) => !draftLinkedRequirementIds.value.includes(r.id));
});

const linkedProducts = computed(() => {
  const all = productStore.products || [];
  return all.filter((p) => draftProductIds.value.includes(p.id));
});

const availableProducts = computed(() => {
  const all = productStore.products || [];
  return all.filter((p) => !draftProductIds.value.includes(p.id));
});

const canDelete = computed(() => {
  if (props.isCreating) return false;

  const idToDelete = isArchitecture.value
    ? baseRequirement.value?.id
    : currentRequirement.value?.id;

  return !!idToDelete;
});

function addProduct(productId) {
  const id = Number(productId);
  if (!draftProductIds.value.includes(id)) {
    draftProductIds.value.push(id);
  }
}

function removeProduct(productId) {
  const id = Number(productId);
  draftProductIds.value = draftProductIds.value.filter((x) => x !== id);
}

function resetMenus() {
  showTitleMenu.value = false;
}

function toggleTitleMenu() {
  const prev = showTitleMenu.value;
  resetMenus();
  showTitleMenu.value = !prev;
}

function changeTitle() {
  editingTitle.value = true;
  resetMenus();
}

function stopEditTitle() {
  editingTitle.value = false;
}

function updateDescription(newDesc) {
  draftDescription.value = newDesc;
}

function updateTags(newTags) {
  draftTags.value = newTags;
}

function updateAttachments(newAtt) {
  draftAttachments.value = newAtt;
}

function addArchitecture(archId) {
  const id = Number(archId);
  if (!draftLinkedArchitectureIds.value.includes(id)) {
    draftLinkedArchitectureIds.value.push(id);
  }
}

function removeArchitecture(archId) {
  const id = Number(archId);
  draftLinkedArchitectureIds.value = draftLinkedArchitectureIds.value.filter(
    (x) => x !== id
  );
}

function addRequirement(reqId) {
  const id = Number(reqId);
  if (!draftLinkedRequirementIds.value.includes(id)) {
    draftLinkedRequirementIds.value.push(id);
  }
}

function removeRequirement(reqId) {
  const id = Number(reqId);
  draftLinkedRequirementIds.value = draftLinkedRequirementIds.value.filter(
    (x) => x !== id
  );
}

function navigateToArchitecture(archId) {
  navigationStore.push({ type: 'requirement', id: Number(archId) });
  emit("navigate-back", { type: 'requirement', id: Number(archId) });
}

function navigateToRequirement(reqId) {
  navigationStore.push({ type: 'requirement', id: Number(reqId) });
  emit("navigate-back", { type: 'requirement', id: Number(reqId) });
}

function setTab(tab) {
  activeImportance.value = tab;
}

function ensureTagsExistFromDraft() {
  const rawTagString = draftTags.value || "";
  const labels = rawTagString
    .split(",")
    .map((t) => t.trim())
    .filter(Boolean);

  for (const label of labels) {
    tagsStore.addTag(label);
  }
}

function nextId() {
  const all = requirementsStore.requirements || [];
  const maxId = all.length
    ? Math.max(...all.map((r) => Number(r.id) || 0))
    : 0;
  return maxId + 1;
}

function getInheritedProductIdsForGroup(groupId) {
  if (groupId == null) return [];

  const siblings = (requirementsStore.requirements || []).filter(
    (r) =>
      r.groupId === groupId &&
      r.importance !== "ARCHITECTURE" &&
      Array.isArray(r.productIds) &&
      r.productIds.length > 0
  );

  return siblings.length ? [...siblings[0].productIds] : [];
}

function saveAllChanges() {
  if (props.isCreating) {
    const all = requirementsStore.requirements || [];
    const newId = nextId();

    const maxGroupId = all.length
      ? Math.max(...all.map((r) => Number(r.groupId) || 0))
      : 0;
    const newGroupId = maxGroupId + 1;

    const importance = activeImportance.value || "MUST";

    const newReq = {
      id: newId,
      groupId: newGroupId,
      importance,
      title: draftTitle.value,
      description: draftDescription.value,
      tags: draftTags.value,
      attachments: draftAttachments.value,
      architectureIds: [...draftLinkedArchitectureIds.value],
      productIds: [...draftProductIds.value],
    };

    requirementsStore.addRequirement(newReq);

    ensureTagsExistFromDraft();

    for (const archId of draftLinkedArchitectureIds.value) {
      requirementsStore.linkArchitectureToRequirement(newId, archId);
    }

    requirementsStore.syncProductsFromRequirement(newId);

    emit("created", newId);
    return;
  }

  if (!currentRequirement.value) return;

  if (isArchitecture.value) {
    if (!baseRequirement.value?.id) return;

    const archId = baseRequirement.value.id;

    requirementsStore.updateRequirement(archId, {
      title: draftTitle.value,
      description: draftDescription.value,
      tags: draftTags.value,
      attachments: draftAttachments.value,
      productIds: [...draftProductIds.value],
    });

    ensureTagsExistFromDraft();

    const existingReqIds =
      requirementsStore
        .getLinkedRequirementsForArchitecture(archId)
        .map((r) => r.id) ?? [];

    const desiredReqIds = draftLinkedRequirementIds.value;

    for (const id of desiredReqIds) {
      if (!existingReqIds.includes(id)) {
        requirementsStore.linkArchitectureToRequirement(id, archId);
      }
    }

    for (const id of existingReqIds) {
      if (!desiredReqIds.includes(id)) {
        requirementsStore.unlinkArchitectureFromRequirement(id, archId);
      }
    }


    return;
  }

  if (!currentRequirement.value.id) {
    if (!baseRequirement.value?.groupId) return;

    const newId = nextId();
    const groupId = baseRequirement.value.groupId;
    const importance = activeImportance.value;

    const inherited = getInheritedProductIdsForGroup(groupId);

    const newReq = {
      id: newId,
      groupId,
      importance,
      title: draftTitle.value,
      description: draftDescription.value,
      tags: draftTags.value,
      attachments: draftAttachments.value,
      architectureIds: [...draftLinkedArchitectureIds.value],
      productIds:
        draftProductIds.value.length > 0
          ? [...draftProductIds.value]
          : inherited,
    };

    requirementsStore.addRequirement(newReq);

    ensureTagsExistFromDraft();

    for (const archId of draftLinkedArchitectureIds.value) {
      requirementsStore.linkArchitectureToRequirement(newId, archId);
    }

    requirementsStore.syncProductsFromRequirement(newId);

    return;
  }

  const reqId = currentRequirement.value.id;

  requirementsStore.updateRequirement(reqId, {
    title: draftTitle.value,
    description: draftDescription.value,
    tags: draftTags.value,
    attachments: draftAttachments.value,
    productIds: [...draftProductIds.value],
  });

  ensureTagsExistFromDraft();

  const existingArchIds =
    requirementsStore
      .getLinkedArchitecturesForRequirement(reqId)
      .map((a) => a.id) ?? [];
  const desiredArchIds = draftLinkedArchitectureIds.value;

  for (const id of desiredArchIds) {
    if (!existingArchIds.includes(id)) {
      requirementsStore.linkArchitectureToRequirement(reqId, id);
    }
  }

  for (const id of existingArchIds) {
    if (!desiredArchIds.includes(id)) {
      requirementsStore.unlinkArchitectureFromRequirement(reqId, id);
    }
  }

  requirementsStore.syncProductsFromRequirement(reqId);
}

onMounted(() => {
  requestAnimationFrame(() => {
    open.value = true;
  });
});

function close() {
  open.value = false;
  setTimeout(() => emit("close"), 300);
}

function goBack() {
  const previousPanel = navigationStore.pop();

  if (previousPanel) {
    emit("navigate-back", previousPanel);
  } else {
    close();
  }
}

function openDeleteConfirm() {
  showDeleteConfirm.value = true;
}

function handleDeleteConfirm() {
  showDeleteConfirm.value = false;

  const idToDelete = props.isCreating
    ? null
    : (isArchitecture.value ? baseRequirement.value?.id : currentRequirement.value?.id);

  if (!idToDelete) {
    close();
    return;
  }

  requirementsStore.removeRequirement(idToDelete);

  close();
}
</script>
