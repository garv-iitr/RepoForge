import {
  Background,
  Controls,
  MarkerType,
  MiniMap,
  ReactFlow,
  useEdgesState,
  useNodesState,
} from "@xyflow/react";
import type { Edge, Node } from "@xyflow/react";
import "@xyflow/react/dist/style.css";
import { useCallback, useEffect, useRef, useState } from "react";
import { sampleEdges, sampleNodes } from "../../utils/dummy";
import FileSidebar from "./sidebar";
import dagre from "@dagrejs/dagre";

const NODE_WIDTH = 172;
const NODE_HEIGHT = 36;

function applyDagreLayout(nodes: Node[], edges: Edge[]) {
  const g = new dagre.graphlib.Graph();
  g.setDefaultEdgeLabel(() => ({}));
  g.setGraph({ rankdir: "TB", nodesep: 80, ranksep: 100 });

  nodes.forEach((node) => {
    g.setNode(node.id, { width: NODE_WIDTH, height: NODE_HEIGHT });
  });
  edges.forEach((edge) => {
    g.setEdge(edge.source, edge.target);
  });

  dagre.layout(g);

  return nodes.map((node) => {
    const { x, y } = g.node(node.id);
    return {
      ...node,
      position: { x: x - NODE_WIDTH / 2, y: y - NODE_HEIGHT / 2 },
    };
  });
}

type GraphProps = {
  repoPath: string;
};

function Graph({ repoPath }: GraphProps) {
  const [nodes, setNodes, onNodesChange] = useNodesState(sampleNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(sampleEdges);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedNode, setSelectedNode] = useState<Node | null>(null);
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  const displayNodeRef = useRef<Node | null>(null);
  const closeTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  if (selectedNode) displayNodeRef.current = selectedNode;

  useEffect(() => {
    const fetchGraphData = async () => {
      try {
        console.log("Fetching graph for:", repoPath);

        const response = await fetch("http://localhost:8000/api/graph", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ directory_path: repoPath }),
        });
        if (!response.ok) {
          throw new Error(`Server rejected request with`);
        }
        const data = await response.json();
        const formattedNodes = data.nodes.map((node: any) => ({
          ...node,
          position: { x: 0, y: 0 },
        }));

        const formattedEdges = data.edges.map((edge: any) => ({
          id: edge.id ?? `${edge.source}-${edge.target}`,
          source: edge.source,
          target: edge.target,
          type: "smoothstep",
          animated: true,
          markerEnd: { type: MarkerType.ArrowClosed, width: 20, height: 20 },
        }));

        setEdges(formattedEdges);
        setNodes(applyDagreLayout(formattedNodes, formattedEdges));
      } catch (error) {
        console.error("API Error:", error);
        alert("Failed to scan directory. Check console for details.");
      } finally {
        setIsLoading(false);
      }
    };

    fetchGraphData();
  }, [repoPath, setNodes, setEdges]);

  const onNodeClick = useCallback(
    (_event: React.MouseEvent, clickedNode: Node) => {
      setSelectedNode(clickedNode);
      setIsSidebarOpen(true);
      setNodes((nds) =>
        nds.map((node) => {
          if (node.id === clickedNode.id) {
            return {
              ...node,
              style: {
                border: "2px solid #c0ca37",
                boxShadow: "0 0 10px rgba(213, 232, 72, 0.5)",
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
    setIsSidebarOpen(false);
    if (closeTimerRef.current) clearTimeout(closeTimerRef.current);
    closeTimerRef.current = setTimeout(() => {
      displayNodeRef.current = null;
    }, 400);
    setNodes((nds) =>
      nds.map((node) => ({
        ...node,
        style: { border: "1px solid #1a192b", boxShadow: "none" },
      })),
    );
  }, [setNodes]);

  if (isLoading) {
    return (
      <div
        style={{
          width: "100vw",
          height: "100vh",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          backgroundColor: "#242424",
          color: "#c0ca37",
          fontFamily: "sans-serif",
          fontSize: "20px",
        }}
      >
        Scanning Codebase...(This may take a minute)
      </div>
    );
  }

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
        <div
          style={{
            width: isSidebarOpen ? "520px" : "0px",
            transition: "width 0.4s cubic-bezier(0.16, 1, 0.3, 1)",
            overflow: "hidden",
            position: "relative",
            zIndex: 10,
          }}
        >
          {displayNodeRef.current && (
            <FileSidebar node={displayNodeRef.current} />
          )}
        </div>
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
