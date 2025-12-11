import { defineStore } from "pinia";
import { ref, computed } from "vue";

export const useRequirementsStore = defineStore("requirements", () => {

  const requirements = ref([]); 

  const allRequirements = computed(() => requirements.value);

  const architectures = computed(() =>
    requirements.value.filter(r => r.importance === "ARCHITECTURE")
  );

  const nonArchitectureRequirements = computed(() =>
    requirements.value.filter(r => r.importance !== "ARCHITECTURE")
  );

  const getById = (id) =>
    requirements.value.find(r => r.id === id) || null;

  const getLinkedArchitecturesForRequirement = (reqId) => {
    const req = getById(reqId);
    if (!req || !Array.isArray(req.architectureIds)) return [];
    return architectures.value.filter(a => req.architectureIds.includes(a.id));
  };

  const getLinkedRequirementsForArchitecture = (archId) => {
    return nonArchitectureRequirements.value.filter(r =>
      Array.isArray(r.architectureIds) &&
      r.architectureIds.includes(archId)
    );
  };

  const getAvailableArchitecturesForRequirement = (reqId) => {
    const req = getById(reqId);
    if (!req) return [];

    const linkedIds = Array.isArray(req.architectureIds) ? req.architectureIds : [];

    return architectures.value.filter(a => !linkedIds.includes(a.id));
  };

  const getAvailableRequirementsForArchitecture = (archId) => {
    return nonArchitectureRequirements.value.filter(r => {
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
    requirements.value.push(req);
  };

  const updateRequirement = (id, partial) => {
    const index = requirements.value.findIndex(r => r.id === id);
    if (index === -1) return;
    requirements.value[index] = {
      ...requirements.value[index],
      ...partial,
    };
  };

  const removeRequirement = (id) => {
    requirements.value = requirements.value.filter(r => r.id !== id);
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
  };

  const unlinkArchitectureFromRequirement = (reqId, archId) => {
    const req = getById(reqId);
    if (!req || !Array.isArray(req.architectureIds)) return;

    req.architectureIds = req.architectureIds.filter(id => id !== archId);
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
  };
});
