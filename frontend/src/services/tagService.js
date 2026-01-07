import axios from "axios"

const server = window.location.hostname

const apiClient = axios.create({baseURL: `http://${server}:8000/api/tags/`})

export const tagService = {
    async getAllTags() {
        try {
            const response = await apiClient.get()
            return response.data
        } catch (error) {
            console.error("Error fetching tags:", error)
            return error
        }
    },

    async create(tagLabel) {
        try {
            const response = await apiClient.post("", {"name": tagLabel})
            return response.data
        } catch (error) {
            console.error("Error creating tag:", error)
            return error
        }
    },

    async update(tagId, newTagLabel) {
        try {
            const response = await apiClient.put(`${tagId}/`, {"label": newTagLabel})
            return response.data
        } catch (error) {
            console.error("Error updating tag:", error)
            return error
        }
    },
    async delete(tagId) {
        try {
            const response = await apiClient.delete(`${tagId}/`)
            return response.data
        } catch (error) {
            console.error("Error deleting tag:", error)
            return error
        }
    }
}