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
    "attachments": null,  // Alltid Null 
    "tags": ["security", "backend"],
    "productIds": [1, 2]
  }
]
```

---

### 4. Get Requirements by Product ID
**Endpoint:** `GET /products/{prod_id}/requirements/ `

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
    "attachments": null,(btw ett krav har inte attachments
                                        men ett krav har en arkitektur som har attachments
                                        ,så kmr vi bara skicka null på detta fält)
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
**Endpoint:** `GET products/<int:prod_id>/architectures`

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
  "tags": [1] ,                    // Optional - Tag IDs  
  "groupId": 2,                 // 

}
```
// Antagande angående requirements:
- Frontend ska skicka groupId när en krav ska skapas
- Samma krav kan dyka upp fler gånger men med olika gruppId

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
    "attachments" :[5,6],         // Optional (list of document (attachment) ids)
    "requirementIds": [3,2]          // Optional (list of req its connected to)
}
```

**Success Response (201):**
```json

{
  "success": true, 
    "id": "architecture.id", 
    "name": "Monolith", 
    "description": "BLa bla",
    "tags": [1,2,3],
    "attachments": [5,6],           // SKA FIX Så att det returnerar namet och inte ID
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

### CRUD Endpoints Needed (Kanske vi behöver CRUD operationer på Dokument(attachments) också?)

**Edit/Update Endpoints:** 

För Updates endpoints borde Request och Response strukturen vara samma som deras POST ekvivalent (men man måste ange ID i URL:en som nedan)


- PUT /api/products/{id}/ - Update product
- PUT /api/architectures/{id}/ - Update architecture  
- PUT /api/requirements/{id}/ - Update requirement



**Delete** (Delete endpoints borde skapas automatisk av DRF så behövs inte göra nåt (dock har jag inte testat))
- Delete /api/products/{id}/ - Update product
- Delete /api/architectures/{id}/ - Update architecture  
- Delete /api/requirements/{id}/ - Update requirement

