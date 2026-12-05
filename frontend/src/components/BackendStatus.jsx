
import { useEffect, useState } from "react";
import { checkBackendHealth } from "../services/api";

function BackendStatus() {
  const [status, setStatus] = useState("Checking backend...");

  useEffect(() => {
    checkBackendHealth()
      .then((data) => {
        setStatus(data.status === "healthy"
          ? "Backend Connected Successfully"
          : "Unexpected backend response");
      })
      .catch(() => {
        setStatus("Backend Connection Failed");
      });
  }, []);

  return (
    <div className="px-6 py-3 text-center text-sm border-t">
      {status}
    </div>
  );
}

export default BackendStatus;
