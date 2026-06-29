import { Panel } from "@xyflow/react";

function Index() {
  return (
    <Panel
      position="bottom-right"
      style={{
        backgroundColor: "#2a2a2a",
        padding: "16px",
        borderRadius: "8px",
        color: "#ddd",
        border: "1px solid #444",
        boxShadow: "0 4px 15px rgba(0,0,0,0.4)",
        fontFamily: "sans-serif",
        margin: "20px",
      }}
    >
      <h4
        style={{
          margin: "0 0 12px 0",
          color: "#aaa",
          fontSize: "12px",
          textTransform: "uppercase",
          letterSpacing: "1px",
        }}
      >
        Index
      </h4>

      <div style={{ display: "flex", flexDirection: "column", gap: "10px" }}>
        {/* Colors */}
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: "8px",
            fontSize: "13px",
          }}
        >
          <div
            style={{
              width: "12px",
              height: "12px",
              borderRadius: "3px",
              background: "hsl(210, 75%, 80%)",
            }}
          ></div>
          <span>Python (.py)</span>
        </div>
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: "8px",
            fontSize: "13px",
          }}
        >
          <div
            style={{
              width: "12px",
              height: "12px",
              borderRadius: "3px",
              background: "hsl(330, 75%, 80%)",
            }}
          ></div>
          <span>Web (JS/TS)</span>
        </div>
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: "8px",
            fontSize: "13px",
          }}
        >
          <div
            style={{
              width: "12px",
              height: "12px",
              borderRadius: "3px",
              background: "hsl(45, 85%, 80%)",
            }}
          ></div>
          <span>C++ / C</span>
        </div>

        {/* Shading rule */}
        <div
          style={{
            marginTop: "8px",
            paddingTop: "8px",
            borderTop: "1px solid #444",
            fontSize: "11px",
            color: "#888",
          }}
        >
          <div style={{ display: "flex", alignItems: "center", gap: "6px" }}>
            <div
              style={{
                width: "12px",
                height: "12px",
                borderRadius: "3px",
                background: "linear-gradient(to right, #fff, #555)",
              }}
            ></div>
            <span>Darker shade = More Lines of Code</span>
          </div>
        </div>
      </div>
    </Panel>
  );
}

export default Index;
