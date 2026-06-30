# RepoForge UI

This is the **React/TypeScript frontend** for the RepoForge Project. It provides an interactive graph-like visualization of repository architecture with integrated AI summaries.

## Tech Stack

* **Framework:** React
* **Build tool:** Vite
* **Language:** Typescript
* **Graph Engine:** @xyflow/react (React Flow)
* **Layout:** Dagre (Directed acyclic graphs)


## Project Structure

```text
ui/
├── public/
├── src/
│   ├── components/
│   │   ├── custom/
│   │   │   ├── button.tsx
│   │   │   ├── button2.tsx
│   │   │   ├── index.tsx
│   │   │   ├── textfield.tsx
│   │   │   └── node.tsx
│   │   └── flow/
│   │       ├── graph.tsx
│   │       └── sidebar.tsx
│   ├── pages/
│   │   └── input_page.tsx
│   ├── services/
│   │   └── api.ts
│   ├── utils/
│   │   ├── dummy.ts
│   │   ├── layout.ts
│   │   └── theme.ts
│   ├── App.tsx
│   ├── index.css
│   └── main.tsx
├── package.json
├── .gitignore
├── README.md
└── vite.config.ts
```

## Setup
1. Open terminal in the `/ui` directory.

2. Ensure you have Node.js (v18+) installed by running `node -v`

3. Install dependencies by running the command `npm install`

4. Start the local Vite development server by running `npm run dev`.
The application will be available at: `http://localhost:5173`

(*Note : By default, the frontend is configured to communicate with the local FastAPI backend.*)

## Core Components

### The Interactive Canvas (`graph.tsx`)
The main grpah viewer. It uses a Dagre layout algorithm to auto-arrange repository file nodes into a clean, readable hierarchy.

* **Dynamic Nodes:** Custom node components that automatically calculate their HSL color shade based on file extension (Python, C++, JS/TS) and line count (LOC).
* **Smart Routing:** Features routing based on scanned path and a dedicated error handling if the backend fails to scan a path.

### 2. AI Context Sidebar (`sidebar.tsx`)
A responsive, sliding panel that activates when a file node is selected.

* **Instant Insights:** Displays file metadata (Number of dependencies, LOC,path).
* **Groq Integration:** Fetches and streams a 2-3 sentence AI-generated summary of the file's logic and purpose directly from the backend API.
* **Caching:** Displays a visual CACHED badge when loading previously generated summaries to highlight performance optimizations.