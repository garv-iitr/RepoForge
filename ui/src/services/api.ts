
const BASE_URL = "http://localhost:8000/api";

export const fetchRepoGraph = async (repoPath: string) => {
  const response = await fetch(`${BASE_URL}/graph`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ directory_path: repoPath }),
  });

  if (!response.ok) {
    throw new Error(`Server rejected request with status: ${response.status}`);
  }

  return response.json();
};