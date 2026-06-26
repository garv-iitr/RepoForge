import { useState } from "react";
import Button from "../components/custom/button";
import TextField from "../components/custom/textfield";

type InputPageProps = {
  onScan: (path: string) => void;
};

function InputPage({ onScan }: InputPageProps) {
  const [repoPath, setRepoPath] = useState("");
  const handleScan = () => {
    if (repoPath.trim() === "") return;
    onScan(repoPath);
  };

  return (
    <div
      style={{
        width: "100vw",
        height: "100vh",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        backgroundColor: "#242424",
        color: "white",
        fontFamily: "sans-serif",
      }}
    >
      <div
        style={{
          padding: "48px",
          backgroundColor: "#363636",
          borderRadius: "12px",
          boxShadow: "0 4px 20px rgba(0,0,0,0.5)",
          display: "flex",
          flexDirection: "column",
          gap: "20px",
          width: "100%",
          maxWidth: "400px",
        }}
      >
        <h1 style={{ margin: 0, fontSize: "28px", textAlign: "center" }}>
          RepoForge
        </h1>
        <p
          style={{
            margin: 0,
            color: "#aaa",
            textAlign: "center",
            fontSize: "14px",
          }}
        >
          Enter the absolute path to your local repository to generate the map.
        </p>
        <TextField
          placeholder="e.g., C:\Projects\my-app"
          value={repoPath}
          onChange={(e) => setRepoPath(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleScan()}
        ></TextField>
        <Button onClick={handleScan} disabled={!repoPath.trim()}>
          Analyze Codebase
        </Button>
      </div>
    </div>
  );
}

export default InputPage;
