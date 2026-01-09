import { defineStore } from "pinia";
import { ref, computed } from "vue";
import { requirementService } from "@/services/requirementService";
import { useTagsStore } from "./tags";

export const useRequirementsStore = defineStore("requirements", () => {
  const requirements = ref([]);

  const allRequirements = computed(() => requirements.value);

  const recentlyFetchedIds = ref([]);

  const tagStore = useTagsStore();

  const fetchRequirements = async (productId) => {
    if (recentlyFetchedIds.value.includes(productId)) return;
    recentlyFetchedIds.value.push(productId)
    const response = await requirementService.getAllRequirements(productId)
    if (response instanceof Error) {
      console.error("Failed to fetch requirements:", response.message)
    } else {
      const requirements = response.map((req) => (
        { 
          tags: convertIdstoLabels(req.tagsIds),
          ...req
        })    
      )
      appendRequirements(requirements)
    }
  }
    
  function convertIdstoLabels(ids) {
    const labels = ids.map((id) => {
      const tag = tagStore.allKnownTags.find((tag) => tag.id === id)
      return tag.label
    })
    return labels.join(', ')
  }
      
  const architectures = computed(() =>
    requirements.value.filter((r) => r.importance === "ARCHITECTURE")
  );

  const nonArchitectureRequirements = computed(() =>
    requirements.value.filter((r) => r.importance !== "ARCHITECTURE")
  );

  const getById = (id) => requirements.value.find((r) => r.id === id) || null;

  const getLinkedArchitecturesForRequirement = (reqId) => {
    const req = getById(reqId);
    if (!req || !Array.isArray(req.architectureIds)) return [];
    const linkedArcs = new Set(architectures.value.filter((a) => req.architectureIds.includes(a.id)))
    return Array.from(linkedArcs)
  };

  const getLinkedRequirementsForArchitecture = (archId) => {
    const arc = getById(archId);
    if (!arc || !Array.isArray(arc.requirementIds)) return [];
    return nonArchitectureRequirements.value.filter(
      (r) => arc.requirementIds.includes(r.id)
    );
  };

  const getAvailableArchitecturesForRequirement = (reqId) => {
    const req = getById(reqId);
    if (!req) return [];

    const linkedIds = Array.isArray(req.architectureIds) ? req.architectureIds : [];

    return architectures.value.filter((a) => !linkedIds.includes(a.id));
  };

  const getAvailableRequirementsForArchitecture = (archId) => {
    return nonArchitectureRequirements.value.filter((r) => {
      const linked = Array.isArray(r.architectureIds) ? r.architectureIds : [];
      return !linked.includes(archId);
    });
  };

  const setRequirements = (list) => {
    if (!Array.isArray(list)) return;
    requirements.value = list;
  };

  const appendRequirement = (req) => {
    if (!req || typeof req !== "object") return;
    requirements.value.push(req)
    const uniqueMap = new Map()
    for (const requirement of requirements.value) {
      uniqueMap.set(requirement.id, requirement)
    }
    requirements.value = Array.from(uniqueMap.values())
  }

  const appendRequirements = (list) => {
    if (!Array.isArray(list)) return;
    requirements.value.push(...list)
    const uniqueMap = new Map()
    for (const requirement of requirements.value) {
      uniqueMap.set(requirement.id, requirement)
    }
    requirements.value = Array.from(uniqueMap.values())
  };


  const addRequirement = (req) => {
    if (!req || typeof req !== "object") return;

    if (!Array.isArray(req.architectureIds)) req.architectureIds = [];
    if (!Array.isArray(req.productIds)) req.productIds = [];
    const requirement = {
      tags: convertIdstoLabels(req.tagsIds),
      ...req,
    };
    appendRequirement(requirement);
  };

  const updateRequirement = (id, partial) => {
    const index = requirements.value.findIndex((r) => r.id === id);
    if (index === -1) return;

    const prev = requirements.value[index];

    const tempNext = {
      ...prev,
      ...partial,
    };
    const next = {
      ...tempNext,
      tags: convertIdstoLabels(tempNext.tagsIds),
    };

    console.log("Updated requirement:", next);
    if (!Array.isArray(next.architectureIds)) next.architectureIds = [];
    if (!Array.isArray(next.productIds)) next.productIds = [];

    requirements.value[index] = next;
    console.log(requirements.value[index])
  };

  const removeRequirement = (id) => {
    requirements.value = requirements.value.filter((r) => r.id !== id);
  };

  const linkArchitectureToRequirement = (reqId, archId) => {
    const req = getById(reqId);
    if (!req) return;

    if (!Array.isArray(req.architectureIds)) {
      req.architectureIds = [];
    }

    if (!req.architectureIds.includes(archId)) {
      req.architectureIds.push(archId);
    }

    syncProductsFromRequirement(reqId);
  };

  const unlinkArchitectureFromRequirement = (reqId, archId) => {
    const req = getById(reqId);
    if (!req || !Array.isArray(req.architectureIds)) return;

    req.architectureIds = req.architectureIds.filter((id) => id !== archId);
  };


  const setProductsForItem = (id, productIds) => {
    const item = getById(id);
    if (!item) return;
    item.productIds = Array.isArray(productIds) ? [...productIds] : [];
  };


  const mergeProductsForItem = (id, productIds) => {
    const item = getById(id);
    if (!item) return;

    const existing = Array.isArray(item.productIds) ? item.productIds : [];
    const incoming = Array.isArray(productIds) ? productIds : [];
    if (incoming.length === 0) return;

    item.productIds = Array.from(new Set([...existing, ...incoming]));
  };

  const syncProductsFromArchitecture = (archId) => {
    const arch = getById(archId);
    if (!arch) return;

    const products = Array.isArray(arch.productIds) ? arch.productIds : [];
    if (products.length === 0) return;

    const linkedReqs = getLinkedRequirementsForArchitecture(archId) ?? [];
    for (const req of linkedReqs) {
      setProductsForItem(req.id, products);
    }
  };

  const syncProductsFromRequirement = (reqId) => {
    const req = getById(reqId);
    if (!req) return;

    const products = Array.isArray(req.productIds) ? req.productIds : [];
    if (products.length === 0) return;

    const linkedArchs = getLinkedArchitecturesForRequirement(reqId) ?? [];
    for (const arch of linkedArchs) {
      mergeProductsForItem(arch.id, products);


    }
  };

  return {
    requirements,

    allRequirements,
    architectures,
    nonArchitectureRequirements,
    getById,
    getLinkedArchitecturesForRequirement,
    getLinkedRequirementsForArchitecture,
    getAvailableArchitecturesForRequirement,
    getAvailableRequirementsForArchitecture,
    fetchRequirements,

    setRequirements,
    addRequirement,
    updateRequirement,
    removeRequirement,
    linkArchitectureToRequirement,
    unlinkArchitectureFromRequirement,

    syncProductsFromRequirement,
    syncProductsFromArchitecture,
  };
});
