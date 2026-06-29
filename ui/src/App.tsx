import { useState } from "react";
import InputPage from "./pages/input_page";
import Graph from "./components/flow/graph";

function App() {
  const [scannedPath, setScannedPath] = useState<string | null>(null);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  if (scannedPath) {
    return (
      <Graph
        repoPath={scannedPath}
        onBack={() => setScannedPath("")}
        onError={(msg) => {
          setErrorMsg(msg);
          setScannedPath("");
        }}
      />
    );
  }
  return (
    <InputPage
      error={errorMsg}
      onScan={(path) => {
        console.log("App.tsx received the path:", path);
        setScannedPath(path);
      }}
    />
  );
}

export default App;
