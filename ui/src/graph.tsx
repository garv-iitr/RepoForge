import {
  Background,
  Controls,
  MiniMap,
  ReactFlow,
  useEdgesState,
  useNodesState,
} from "@xyflow/react";
import type { Node, Edge } from "@xyflow/react";
import "@xyflow/react/dist/style.css";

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
  { id: "e-main-db", source: "main.py", target: "database.py" },
  { id: "e-main-utils", source: "main.py", target: "utils.py" },
];

function Graph() {
  const [nodes, setNodes, onNodesChange] = useNodesState(sampleNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(sampleEdges);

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
            fitView
          >
            <Background></Background>
            <Controls></Controls>
            <MiniMap></MiniMap>
          </ReactFlow>
        </div>
      </div>
    </>
  );
}

export default Graph;
