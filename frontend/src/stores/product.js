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
        toggleProductSelection(productId, isChecked) {
            const index = this.selectedProductIds.indexOf(productId)
            if (isChecked && index === -1) {
                this.selectedProductIds.push(productId)
            } else if (!isChecked && index !== -1) {
                this.selectedProductIds.splice(index, 1)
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