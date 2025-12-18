import { defineStore } from "pinia";
import { dummyProducts } from "../data/dummyData";

export const useProductStore = defineStore("productStore", {
  state: () => ({
    products: dummyProducts,
    selectedProductIds: [],
  }),

    actions: {
        setProducts(products) {
            this.products = products
        },
        addProduct(product) {
            this.products.push(product)
        },
        updateProduct(productId, updates) {
            const index = this.products.findIndex(p => p.id === productId)
            if (index !== -1) {
                this.products[index] = { ...this.products[index], ...updates }
            }
        },
        removeProduct (productId) {
            this.products = this.products.filter(product => product.id !== productId);
            this.selectedProductIds = this.selectedProductIds.filter(id => id !== productId);
        }

    },
    getters: {
        getProductsWithStatus: (state) => {
            const selectedSet = new Set(state.selectedProductIds)
            return state.products.map(product => ({
                ...product,
                checked: selectedSet.has(product.id)
            }))
        },
        getSelectedProducts() {
            return this.getProductsWithStatus.filter(p => p.checked)
        }
    }
})