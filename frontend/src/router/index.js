import { createRouter, createWebHistory } from "vue-router";
import Dashboard from "../views/DashboardView.vue";
import TestView from "@/views/TestView.vue";

const routes = [
  { path: "/", component: Dashboard },
  { path: "/test", component: TestView }

];

export default createRouter({
  history: createWebHistory(),
  routes,
});
