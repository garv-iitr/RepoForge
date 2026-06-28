import { Handle, Position, type NodeProps } from "@xyflow/react";
import { getNodeStyle } from "../../utils/node_theme";

function CustomNode({ data, selected }: NodeProps) {
  const filename = (data.label as string) || "unknown";
  const loc = (data.loc as number) || 0;
  const { bgColor, borderColor, textColor } = getNodeStyle(
    filename,
    loc,
    selected,
  );
  return (
    <div
      style={{
        padding: "12px",
        background: bgColor,
        color: textColor,
        border: selected
          ? `3px solid ${borderColor}`
          : `1px solid ${borderColor}`,
        boxShadow: selected
          ? "0 0 15px rgba(192, 202, 55, 0.6)"
          : "0 2px 4px rgba(0,0,0,0.1)",
        borderRadius: "6px",
        fontSize: "12px",
        fontFamily: "sans-serif",
        textAlign: "center",
        minWidth: "150px",
        transition: "all 0.2s ease-in-out",
      }}
    >
      <Handle
        type="target"
        position={Position.Top}
        style={{ background: borderColor }}
      />

      <div style={{ wordBreak: "break-word" }}>{filename}</div>

      <Handle
        type="source"
        position={Position.Bottom}
        style={{ background: borderColor }}
      />
    </div>
  );
}

export default CustomNode;
