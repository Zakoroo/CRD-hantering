import axios from "axios"

const server = window.location.hostname

const apiClient = axios.create({baseURL: `http://${server}:8000/api/products/`})

export const productService = {
    async getAllProducts() {
        try {
            const response = await apiClient.get()
            return response.data
        } catch (error) {
            console.error("Error fetching products:", error)
            return error
        }
    },

    async create(productName) {
        try {
            const response = await apiClient.post("", {"title": productName})
            return response.data
        } catch (error) {
            console.error("Error creating product:", error)
            return error
        }
    },

    async update(productId, newProductTitle) {
        try {
            const response = await apiClient.put(`${productId}/`, newProductTitle)
            return response.data
        } catch (error) {
            console.error("Error updating product:", error)
            return error
        }
    },
    async delete(productId) {
        try {
            const response = await apiClient.delete(`${productId}/`)
            return response.data
        } catch (error) {
            console.error("Error deleting product:", error)
            return error
        }
    }
}