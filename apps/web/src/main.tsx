import React from "react";
import ReactDOM from "react-dom/client";
import { Toaster } from "react-hot-toast";
import App from "./App";
import "./style.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
    <Toaster position="bottom-right" toastOptions={{ duration: 3000, style: { background: "#1a1624", color: "#f5f1ff" } }} />
  </React.StrictMode>
);