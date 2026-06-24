import {
  Background,
  Controls,
  MarkerType,
  MiniMap,
  ReactFlow,
  useEdgesState,
  useNodesState,
} from "@xyflow/react";
import type { Node, Edge } from "@xyflow/react";
import "@xyflow/react/dist/style.css";
import { useCallback, useState } from "react";

const sampleNodes: Node[] = [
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

const sampleEdges: Edge[] = [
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

function Graph() {
  const [nodes, setNodes, onNodesChange] = useNodesState(sampleNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(sampleEdges);
  const [selectedNode, setSelectedNode] = useState<Node | null>(null);

  const onNodeClick = useCallback(
    (_event: React.MouseEvent, clickedNode: Node) => {
      setSelectedNode(clickedNode);
      setNodes((nds) =>
        nds.map((node) => {
          if (node.id === clickedNode.id) {
            return {
              ...node,
              style: {
                border: "2px solid #dae448",
              },
            };
          }
          return {
            ...node,
            style: { border: "1px solid #1a192b", boxShadow: "none" },
          };
        }),
      );
    },
    [setNodes],
  );

  const onPaneClick = useCallback(() => {
    setSelectedNode(null);
    setNodes((nds) =>
      nds.map((node) => ({
        ...node,
        style: { border: "1px solid #1a192b", boxShadow: "none" },
      })),
    );
  }, [setNodes]);

  return (
    <>
      <div
        style={{
          width: "100vw",
          height: "100vh",
          display: "flex",
          position: "relative",
        }}
      >
        <div style={{ flexGrow: 1, height: "100%", width: "100%" }}>
          <ReactFlow
            nodes={nodes}
            edges={edges}
            onNodesChange={onNodesChange}
            onEdgesChange={onEdgesChange}
            onNodeClick={onNodeClick}
            onPaneClick={onPaneClick}
            fitView
          >
            <Background color="#6a6a6a" bgColor="#363636"></Background>
            <Controls></Controls>
            <MiniMap></MiniMap>
          </ReactFlow>
        </div>
      </div>
    </>
  );
}

export default Graph;
