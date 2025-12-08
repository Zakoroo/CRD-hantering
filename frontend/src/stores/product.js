import { defineStore } from "pinia";

export const useProductStore = defineStore( 'productFilter', {
    state: () => ({
        products: [],
        selectedProductIds: [],
    }),
    actions: {
        setProducts(products){
            this.products = products
        },
        addProduct(product){
            this.products.push(product)
        },
        toggleProductSelection(productId, isChecked){
            const index = this.selectedProductIds.indexOf(productId);
            
            if (isChecked && index === -1) {
                this.selectedProductIds.push(productId);
            } else if (!isChecked && index !== -1) {
                this.selectedProductIds.splice(index, 1);
            }
        }
    },
    getters: {
        getProductsWithStatus: (state) => {
            const selectedSet = new Set(state.selectedProductIds);
            
            return state.products.map(product => ({
                ...product,
                checked: selectedSet.has(product.id)
            }));
        },
        
        getSelectedProducts: (state, getters) => {
            return getters.getProductsWithStatus.filter(p => p.checked);
        }
    }
})