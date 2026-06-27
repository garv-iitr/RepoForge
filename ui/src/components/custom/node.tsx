import { Handle, Position, type NodeProps } from "@xyflow/react";

function CustomNode({ data, selected }: NodeProps) {
  return (
    <div
      style={{
        padding: "10px",
        background: "#fff",
        color: "#222",
        border: selected ? "2px solid #555" : "1px solid #1a192b",
        borderRadius: "3px",
        fontSize: "12px",
        fontFamily: "sans-serif",
        textAlign: "center",
        minWidth: "150px",
      }}
    >
      <Handle type="target" position={Position.Top} />

      <div style={{ wordBreak: "break-word" }}>{data.label as string}</div>

      <Handle type="source" position={Position.Bottom} />
    </div>
  );
}

export default CustomNode;
