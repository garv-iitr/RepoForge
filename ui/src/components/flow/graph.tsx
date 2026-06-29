import {
  Background,
  Controls,
  MarkerType,
  MiniMap,
  ReactFlow,
  useEdgesState,
  useNodesState,
} from "@xyflow/react";
import type { Node } from "@xyflow/react";
import "@xyflow/react/dist/style.css";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { sampleEdges, sampleNodes } from "../../utils/dummy";
import FileSidebar from "./sidebar";
import { fetchRepoGraph } from "../../services/api";
import { applyDagreLayout } from "../../utils/layout";
import CustomNode from "../custom/node";
import BackButton from "../custom/button2";
import Index from "../custom";

type GraphProps = {
  repoPath: string;
  onBack: () => void;
  onError: (errorMessage: string) => void;
};

function Graph({ repoPath, onBack, onError }: GraphProps) {
  const [nodes, setNodes, onNodesChange] = useNodesState(sampleNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(sampleEdges);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedNode, setSelectedNode] = useState<Node | null>(null);
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  const displayNodeRef = useRef<Node | null>(null);
  const closeTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  if (selectedNode) displayNodeRef.current = selectedNode;
  const nodeTypes = useMemo(() => ({ custom: CustomNode }), []);

  useEffect(() => {
    const fetchGraphData = async () => {
      try {
        console.log("I should be getting graph for ", repoPath);
        const data = await fetchRepoGraph(repoPath);
        const formattedNodes = data.nodes.map((node: any) => ({
          ...node,
          type: "custom",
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
        onError(
          "Directory scan failed. Double-check the absolute path and try again.",
        );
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
    },
    [],
  );

  const onPaneClick = useCallback(() => {
    setSelectedNode(null);
    setIsSidebarOpen(false);
    if (closeTimerRef.current) clearTimeout(closeTimerRef.current);
    closeTimerRef.current = setTimeout(() => {
      displayNodeRef.current = null;
    }, 400);
  }, []);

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
        {!isSidebarOpen && (
          <BackButton
            onClick={onBack}
            style={{
              position: "absolute",
              top: "20px",
              left: "20px",
              zIndex: 50,
              backgroundColor: "#2a2a2a",
              color: "white",
              border: "1px solid #444",
              borderRadius: "4px",
            }}
          >
            ← Back
          </BackButton>
        )}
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
            nodeTypes={nodeTypes}
            onNodeClick={onNodeClick}
            onPaneClick={onPaneClick}
            fitView
          >
            <Background color="#6a6a6a" bgColor="#363636"></Background>
            <Controls></Controls>
            <Index></Index>
          </ReactFlow>
        </div>
      </div>
    </>
  );
}

export default Graph;
