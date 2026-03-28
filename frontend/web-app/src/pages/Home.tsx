import React, { useEffect, useState } from "react"

export default function Home() {

  const [status, setStatus] = useState("Checking backend...")

  useEffect(() => {

    fetch("http://localhost:8000/health")
      .then(res => res.json())
      .then(() => setStatus("Backend API running ✅"))
      .catch(() => setStatus("Backend not reachable ❌"))

  }, [])

  return (
    <div>
      <h2>Platform Status</h2>
      <p>{status}</p>
    </div>
  )
}