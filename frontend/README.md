# Frontend

The requirements dashboard uses Vue 3, Pinia, Vue Router, PrimeVue, and Tailwind CSS. Axios handles REST calls, and a WebSocket client applies backend change events to the Pinia stores.

## Run locally

Use Node.js 20.19+ on the 20.x line or Node.js 22.12+. Start [the backend](../backend/README.md#run-locally) on port 8000 before opening the frontend. The browser connects to the API and WebSocket on port 8000 of the same host.

For a demo that keeps sample data across refreshes, follow the [preview and sample data steps](../README.md#run-the-demo).

For development with hot reload, run from `frontend/`:

```sh
npm ci
npm run dev -- --host 127.0.0.1
```

Open [http://127.0.0.1:5173/](http://127.0.0.1:5173/). Development mode clears the local database whenever the page initializes. Use a disposable database and choose **DevMode: Seed Database** in the dashboard to load sample data.

The [API playground](http://127.0.0.1:5173/test) shows basic create, list, and delete operations for requirements, products, and tags.

## Build and tests

| Task | Command from `frontend/` |
| --- | --- |
| Build the frontend | `npm run build` |
| Run Vitest once | `npm run test:unit -- --run` |
| Install Playwright browsers | `npx playwright install` |
| Run Playwright | `npm run test:e2e` |

The Vitest test covers the original `HelloWorld` component. The Playwright smoke test still expects the Vue starter heading, **You did it!**, while the dashboard renders **CRD Management**.
