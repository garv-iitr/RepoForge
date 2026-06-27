import type { Node } from "@xyflow/react";
import { useEffect, useState } from "react";
type FileSidebarProps = {
  node: Node;
};

function FileSidebar({ node }: FileSidebarProps) {
  const [summary, setSummary] = useState<string | null>(null);
  const [isAiLoading, setIsAiLoading] = useState(false);
  const [isCached, setIsCached] = useState(false);

  useEffect(() => {
    const fetchSummary = async () => {
      setIsAiLoading(true);
      setSummary(null);
      setIsCached(false);
      try {
        const response = await fetch("http://localhost:8000/api/summary", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ file_path: node.id }),
        });

        if (!response.ok) throw new Error("Failed to fetch summary");

        const data = await response.json();

        if (data.error) {
          throw new Error(data.error);
        }

        setSummary(data.summary);
        setIsCached(data.cached);
      } catch (error) {
        console.error("API Error:", error);
        alert("Failed to fetch ai summary. Check console for details.");
      } finally {
        setIsAiLoading(false);
      }
    };
    if (node?.id) {
      fetchSummary();
    }
  }, [node.id]);

  return (
    <div
      style={{
        width: "400px",
        height: "100%",
        backgroundColor: "#2a2a2a",
        borderRight: "1px solid #444",
        padding: "24px",
        display: "flex",
        flexDirection: "column",
        gap: "24px",
        color: "white",
        boxShadow: "10px 0 30px rgba(0,0,0,0.3)",
        overflowY: "auto",
        zIndex: 50,
        transition: "transform 0.4s cubic-bezier(0.16, 1, 0.3, 1)",
        transform: "translateX(0)",
      }}
    >
      <div>
        <h2
          style={{
            margin: 0,
            fontSize: "22px",
            color: "#c0ca37",
            wordBreak: "break-all",
          }}
        >
          {node.data.label as string}
        </h2>
        <p
          style={{
            margin: "4px 0 0 0",
            fontSize: "12px",
            color: "#888",
            wordBreak: "break-all",
          }}
        >
          {node.id}
        </p>
      </div>

      <div
        style={{
          backgroundColor: "#1e1e1e",
          padding: "16px",
          borderRadius: "8px",
        }}
      >
        <p style={{ margin: "0 0 8px 0", fontSize: "14px", color: "#aaa" }}>
          Lines of Code:{" "}
          <strong style={{ color: "#fff" }}>{node.data.loc as number}</strong>
        </p>
        <p style={{ margin: 0, fontSize: "14px", color: "#aaa" }}>
          Dependencies:{" "}
          <strong style={{ color: "#fff" }}>
            {(node.data.dependencies as string[])?.length || 0}
          </strong>
        </p>
      </div>

      <div style={{ flexGrow: 1, display: "flex", flexDirection: "column" }}>
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            marginBottom: "12px",
            borderBottom: "1px solid #444",
            paddingBottom: "8px",
          }}
        >
          <h3 style={{ margin: 0, fontSize: "16px" }}>AI Core Analysis</h3>
          {isCached && (
            <span
              style={{
                fontSize: "10px",
                backgroundColor: "#3a3a3a",
                padding: "2px 6px",
                borderRadius: "4px",
                color: "#c0ca37",
              }}
            >
              CACHED
            </span>
          )}
        </div>

        {isAiLoading ? (
          <div
            style={{
              color: "#888",
              fontStyle: "italic",
              fontSize: "14px",
              marginTop: "10px",
            }}
          >
            Analyzing file logic...
          </div>
        ) : (
          <div
            style={{
              fontSize: "14px",
              lineHeight: "1.6",
              color: "#ddd",
              marginTop: "10px",
            }}
          >
            {summary}
          </div>
        )}
      </div>
    </div>
  );
}

export default FileSidebar;
