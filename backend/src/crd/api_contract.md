# API Contract Documentation

Base URL: `http://localhost:8000/api`

---

## GET Endpoints

### 1. Get All Products
**Endpoint:** `GET /products/`

**Response:**
```json
[
  {
    "id": 1,
    "name": "Mobile App",
    "tagIds": [1, 2, 3]
  }
]
```

---

### 2. Get All Tags
**Endpoint:** `GET /tags/`

**Response:**
```json
[
  {
    "id": 1,
    "label": "urgent",
    "color": "#FF0000"
  }
]
```

---

### 3. Get All Requirements
**Endpoint:** `GET /requirements/`

**Response:**
```json
[
  {
    "id": 1,
    "groupId": 1,
    "importance": "must",
    "title": "User Authentication",
    "description": "Users must be able to login",
    "attachments": "Auth Architecture",  // Architecture?
    "tags": ["security", "backend"],
    "productIds": [1, 2]
  }
]
```

---

### 4. Get Requirements by Product ID
**Endpoint:** `GET /requirement/{prod_id}/`

**URL Parameters:**
- `prod_id` (integer) - Product ID

**Response:**
```json
[
  {
    "id": 1,
    "groupId": 1,
    "importance": "must",
    "title": "User Authentication",
    "description": "Users must be able to login",
    "attachments": "Auth Architecture",(btw ett krav har inte attachments
                                        men ett krav har en arkitektur som har attachments)
    "tags": ["security", "backend"],
    "productIds": [1, 2]
  }
]
```

---

### 5. Get All Architectures
**Endpoint:** `GET /architectures/`

**Response:**
```json
[
  {
    "id": 119,
    "importance": "ARCHITECTURE",
    "title": "Search architecture",
    "description": "Central search service with indexing",
    "tagsIds": [1, 4, 5],
    "attachments": ["design.pdf", "spec.docx"],
    "productIds": [28, 4, 3],
    "requirementIds": [0, 1, 6]
  }
]
```

---

### 6. Get Architecture by Product ID
**Endpoint:** `GET /architecture/{prod_id}/`

**URL Parameters:**
- `prod_id` (integer) - Product ID

**Response:**
```json
[
{
  "id": 119,
  "importance": "ARCHITECTURE",
  "title": "Search architecture",
  "description": "Central search service with indexing",
  "tagsIds": [1, 4, 5],
  "attachments": ["design.pdf"],
  "productIds": [28, 4, 3],
  "requirementIds": [0, 1, 6]
}
]
```

**Error Response (404):**
```json
{
  "error": "Architecture not found"
}
```

---

### 7. Get Document by ID
**Endpoint:** `GET /documents/{doc_id}/`

**URL Parameters:**
- `doc_id` (integer) - Document ID

**Response:**
```json
{
  "id": 1,
  "name": "requirements.pdf",
  "data": "/media/documents/requirements.pdf" (vet ej riktigt vad ska returneras här)
}
```

**Error Response (404):**
```json
{
  "error": "Document not found"
}
```

---

## POST Endpoints

### 8. Create Tag
**Endpoint:** `POST /tags/`

**Request Body (JSON):**  
```json
{  
  "name": "urgent",       // Required - Tag name  
  "color": "#FF0000",     // Required - Hex color  
  "products": [1, 2],     // Optional - List of Product IDs  
  "requirements": [3]     // Optional - List of Requirement IDs  
}
```

**Success Response (201):**
```json  
{  
  "color": "#FF0000",
  "id": 1,
  "label" : "urgent"
}
```

---

### 9. Create Product
**Endpoint:** `POST /products/`

**Request Body (JSON):**  
```json
{  
  "name": "Mobile App",             // Required - Product name  
  "description": "iOS and Android app",  // Required - Product description  
  "tags": [1, 2],                    // Optional - Tag IDs  
  "requirements": [3,2]             // Optional - Requirement IDs  
}
```

**Success Response (201):**
```json  
{  
  "success": true,
  "id": 1,
  "name": "Mobile App",
  "tagIds" : [1,2]         // Returns a list or null if empty
}
```


---

### 10. Create Requirement
**Endpoint:** `POST /requirements/`

**Request Body (JSON):**
```json  
{  
  "importance": "MUST",           // Required - Importance level  
  "title": "User Auth",           // Required - Title (default: "untitled")  
  "description": "Login system",  // Optional - Description  
  "architecture": 1,              // Optional - Architecture ID  
  "products": [1, 2],             // Optional - Product IDs  
  "tags": [1]                     // Optional - Tag IDs  
}
```

**Success Response (201):**
```json
{
  "success": true,
  "id": 1,
  "title": "User Auth",
   "description": "Login system",
    "architecture": 1,              // Or null if not given
    "products" : [1,2],             // Null if not given
    "tags": [1],                    // Null if not given
    }
```


### 11. Create Architecture
**Endpoint:** `POST /architectures/`

**Request Body (JSON):**
```json  
{  
    "name" : "Monolith",  
    "description" : "BLa bla", 
    "tags" : [1,2,3],           // Optional (list of tag ids), 
    "documents" :[5,6],         // Optional (list of document ids)
    "requirementIds": [3,2]          // Optional (list of req its connected to)
}
```

**Success Response (201):**
```json

{
  "success": true, 
    "id": "architecture.id", 
    "name": "name", 
    "description": "description",
    "tags": [1,2,3],
    "documents": [5,6],
    "requirementIds": [3,4]
}
```

## Delete Endpoints

### 12. Delete Tag
**Endpoint:** `DELETE /tags/<int:tag_id>/`

**Success Response**
```json

{"success": true}

```


## TO DO

### CRUD Endpoints Needed

**Edit/Update Endpoints:**
- PUT /api/products/{id}/ - Update product
- PUT /api/architectures/{id}/ - Update architecture  
- PUT /api/requirements/{id}/ - Update requirement

**Delete**
- Delete /api/products/{id}/ - Update product
- Delete /api/architectures/{id}/ - Update architecture  
- Delete /api/requirements/{id}/ - Update requirement


**Linking Endpoints (Join Tables):** (Can use our viewset, and serializers)
- POST /api/products/{id}/tags/ - Link tag to product
- DELETE /api/products/{id}/tags/{tag_id}/ - Unlink tag from product
- POST /api/products/{id}/requirements/ - Link requirement to product
- DELETE /api/products/{id}/requirements/{req_id}/ - Unlink requirement from product
- POST /api/architectures/{id}/tags/ - Link tag to architecture
- DELETE /api/architectures/{id}/tags/{tag_id}/ - Unlink tag from architecture
- POST /api/requirements/{id}/tags/ - Link tag to requirement
- DELETE /api/requirements/{id}/tags/{tag_id}/ - Unlink tag from requirement

