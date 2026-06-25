import React from "react";

interface TextFieldProps extends React.InputHTMLAttributes<HTMLInputElement> {}

export default function TextField(props: TextFieldProps) {
  return (
    <input
      {...props}
      style={{
        padding: "12px",
        borderRadius: "6px",
        border: "1px solid #555",
        backgroundColor: "#222",
        color: "white",
        fontSize: "14px",
        outline: "none",
        width: "100%", // Ensures it fills the container properly
        ...props.style,
      }}
    />
  );
}
