# 🛠️ RepoForge

Jumping into a massive, unfamiliar codebase can be overwhelming. **RepoForge** solves this by transforming local Git repositories into interactive, visual architecture maps.

By automatically parsing folder structures, extracting inter-file dependencies via AST, and utilizing Google Gemini AI to generate plain-English summaries, RepoForge provides an intuitive bird's-eye view of any project.

## 🏗️ Architecture (Monorepo)

This project is separated into two distinct environments to separate concerns between the visual graph rendering and the heavy file-parsing logic.

* **`/ui` (Frontend):** A React application utilizing React Flow to render an infinite, draggable, auto-layout canvas of the codebase.
* **`/api` (Backend):** A fast Python/FastAPI server that traverses directories, parses dependencies, and caches AI summaries in a local SQLite database.

## 🚀 Getting Started

To run RepoForge locally, you will need to start both the backend server and the frontend development server.

Please refer to the specific documentation in each folder for setup instructions:

1. **[Backend Setup Instructions](./api/README.md)**
2. **[Frontend Setup Instructions](./ui/README.md)**

## 🤝 The Team

* **Garv** - Backend Engine & AI Integration
* **Shasak** - Frontend Visualization & React Flow
