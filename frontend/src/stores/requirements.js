import { defineStore } from "pinia";
import { ref, computed } from "vue";
import { dummyRequirements } from "../data/dummyData";

export const useRequirementsStore = defineStore("requirements", () => {
  const requirements = ref([...dummyRequirements]);

  const allRequirements = computed(() => requirements.value);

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
    return architectures.value.filter((a) => req.architectureIds.includes(a.id));
  };

  const getLinkedRequirementsForArchitecture = (archId) => {
    return nonArchitectureRequirements.value.filter(
      (r) => Array.isArray(r.architectureIds) && r.architectureIds.includes(archId)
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

  const addRequirement = (req) => {
    if (!req || typeof req !== "object") return;

    if (!Array.isArray(req.architectureIds)) req.architectureIds = [];
    if (!Array.isArray(req.productIds)) req.productIds = [];

    requirements.value.push(req);
  };

  const updateRequirement = (id, partial) => {
    const index = requirements.value.findIndex((r) => r.id === id);
    if (index === -1) return;

    const prev = requirements.value[index];

    const next = {
      ...prev,
      ...partial,
    };

    if (!Array.isArray(next.architectureIds)) next.architectureIds = [];
    if (!Array.isArray(next.productIds)) next.productIds = [];

    requirements.value[index] = next;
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
