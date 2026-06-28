import React from "react";

type ButtonProps = React.ButtonHTMLAttributes<HTMLButtonElement>;

function BackButton({ children, style, ...props }: ButtonProps) {
  return (
    <button
      style={{
        padding: "8px 16px",
        cursor: "pointer",
        fontFamily: "sans-serif",
        ...style,
      }}
      {...props}
    >
      {children}
    </button>
  );
}

export default BackButton;
