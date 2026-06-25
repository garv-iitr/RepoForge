import React from "react";

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  children: React.ReactNode;
}

export default function Button({ children, disabled, ...props }: ButtonProps) {
  return (
    <button
      disabled={disabled}
      style={{
        padding: "12px",
        borderRadius: "6px",
        border: "none",
        backgroundColor: disabled ? "#555" : "#c0ca37",
        color: disabled ? "#888" : "#000",
        fontWeight: "bold",
        fontSize: "14px",
        cursor: disabled ? "not-allowed" : "pointer",
        transition: "all 0.2s ease-in-out",
        width: "100%",
      }}
      {...props}
    >
      {children}
    </button>
  );
}
