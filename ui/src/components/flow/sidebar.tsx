import type { Node } from "@xyflow/react";
type FileSidebarProps = {
  node: Node;
};

function FileSidebar({ node }: FileSidebarProps) {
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
    </div>
  );
}

export default FileSidebar;
