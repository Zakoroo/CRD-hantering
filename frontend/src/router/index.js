import { createRouter, createWebHistory } from "vue-router";
import Dashboard from "../views/DashboardView.vue";

const routes = [
  { path: "/", component: Dashboard }
];

export default createRouter({
  history: createWebHistory(),
  routes,
});
