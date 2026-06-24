import { type Node,type Edge, MarkerType } from "@xyflow/react";

export const sampleNodes: Node[] = [
  {
    id: "main.py",
    position: { x: 250, y: 50 },
    data: { label: "main.py", loc: 45, type: "python" },
  },
  {
    id: "database.py",
    position: { x: 100, y: 200 },
    data: { label: "database.py", loc: 210, type: "python" },
  },
  {
    id: "utils.py",
    position: { x: 400, y: 200 },
    data: { label: "utils.py", loc: 85, type: "python" },
  },
];

export const sampleEdges: Edge[] = [
  {
    id: "e-main-db",
    source: "main.py",
    target: "database.py",
    type: "smoothstep",
    animated: true,
    markerEnd: {
      type: MarkerType.ArrowClosed,
      width: 20,
      height: 20,
    },
  },
  {
    id: "e-main-utils",
    source: "main.py",
    target: "utils.py",
    type: "smoothstep",
    animated: true,
    markerEnd: {
      type: MarkerType.ArrowClosed,
      width: 20,
      height: 20,
    },
  },
];
