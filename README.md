# CRD Management

A team-built web app for managing software requirements across products. The dashboard shows what needs to ship, what can wait, and which architecture decisions support each requirement.

[Run the demo](#run-the-demo) · [Architecture](#architecture) · [Development guides](#development-guides)

## What it does

- **Compare priorities.** The board shows related Must, Should, and Could requirements side by side.
- **Trace requirements to products and architecture.** Link requirements to the products they apply to, open related architecture records, and narrow the board by product and tag.
- **See changes across sessions.** The backend broadcasts changes to requirements, products, and tags over WebSockets so connected dashboards can update without a page refresh.

![Requirements dashboard showing Must, Should, Could, and Architecture columns for the sample Web Banking Portal](docs/dashboard.png)

## Run the demo

You’ll need Python 3.12+, PostgreSQL, and a Node.js version supported by the frontend (20.19+ on the 20.x line, or 22.12+).

1. Follow the [backend setup guide](backend/README.md) to create the local database, apply migrations, and start Django on port 8000.
2. In a second terminal, start the frontend from the repository root.

   ```sh
   cd frontend
   npm ci
   npm run build
   npm run preview -- --host 127.0.0.1
   ```

3. Load the sample data at [http://127.0.0.1:8000/api/populate/](http://127.0.0.1:8000/api/populate/), then open the [dashboard](http://127.0.0.1:4173/). The seed route replaces the contents of the local demo database.

Check the box beside **Web Banking Portal**, then use the search bar to select **Tags** and **Security**. Open a requirement to see its description, linked products, and related architecture. To see live updates, select the same product in a second tab and edit a requirement in the first.

## Architecture

```mermaid
flowchart LR
    UI["Vue 3 dashboard<br/>Pinia, PrimeVue, Tailwind CSS"]
    API["Django REST Framework"]
    DB[("PostgreSQL")]
    WS["Django Channels"]

    UI <-->|REST requests and responses| API
    API <-->|Reads and writes| DB
    API -->|Create, update, and delete events| WS
    WS -->|WebSocket updates| UI
```

The REST API handles reads and writes for requirements, products, and tags. A Django Channels broadcast sends changes to connected browsers, where Pinia updates the dashboard state.

[API views](backend/src/crd/views.py) · [Data model](backend/src/crd/models.py) · [WebSocket handler](backend/src/Mixins/realtime.py) · [Vue dashboard](frontend/src/views/DashboardView.vue) · [Architecture diagrams](docs/diagrams/)

## Development guides

- [Backend setup, API documentation, and tests](backend/README.md)
- [Frontend setup, build, and test commands](frontend/README.md)
