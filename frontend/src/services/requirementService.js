import axios from "axios"

const server = window.location.hostname

const apiClient = axios.create({baseURL: `http://${server}:8000/api/requirements/`})

export const requirementService = {
    async getAllRequirements(productId) {
        try {
            const response = await apiClient.get(`?product=${productId}`)
            console.log("Fetched requirements:", response.data)
            return response.data
        } catch (error) {
            console.error("Error fetching requirements:", error)
            return error
        }
    },

    async create(requirementData) {
        console.log("Created requirement:", requirementData)
        try {
            const response = await apiClient.post("", requirementData)
            return response.data
        } catch (error) {
            console.error("Error creating requirement:", error)
            return error
        }
    },

    async update(reqId, newReqData) {
        console.log("Updated requirement:", reqId)
        try {
            const response = await apiClient.patch(`${reqId}/`, newReqData)
            return response.data
        } catch (error) {
            console.error("Error updating requirement:", error)
            return error
        }
    },
    async delete(reqId) {
        try {
            const response = await apiClient.delete(`${reqId}/`)
            return response.data
        } catch (error) {
            console.error("Error deleting req:", error)
            return error
        }
    }
}