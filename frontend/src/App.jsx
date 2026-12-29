
import { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [prompt, setPrompt] = useState("");
  const [action, setAction] = useState("read_data");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [logs, setLogs] = useState([]);
  const [logsLoading, setLogsLoading] = useState(false);

  const API_URL = "http://127.0.0.1:5000";
  
useEffect(() => {
  const fetchLogs = async () => {
    setLogsLoading(true);

    try {
      const response = await fetch(`${API_URL}/api/logs`);
      const data = await response.json();

      if (!response.ok) {
        throw new Error("Failed to fetch logs");
      }

      setLogs(data.logs || []);
    } catch (error) {
      console.error("Error fetching activity logs:", error);
    } finally {
      setLogsLoading(false);
    }
  };

  fetchLogs();
}, []);

  const scanPrompt = async () => {
    if (!prompt.trim()) {
      alert("Please enter a prompt first.");
      return;
    }

    setLoading(true);
    setResult(null);

    try {
      const response = await fetch(`${API_URL}/api/assess`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ prompt, action }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Assessment failed");
      }

      setResult(data);
      const logsResponse = await fetch(`${API_URL}/api/logs`);
      const logsData = await logsResponse.json();
      setLogs(logsData.logs || []);
    } catch (error) {
      alert("Backend connection failed. Make sure the Flask server is running.");
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const risk = result?.security_assessment;

  return (
    <div className="app">
      <aside className="sidebar">
        <h2 className="logo">🛡 AgentShield</h2>
        <p className="sidebar-subtitle">AI Security Platform</p>

        
<nav>
  <a href="#dashboard" className="active">▦ Dashboard</a>
  <a href="#permissions">🔐 Permissions</a>
  <a href="#scanner">⌕ Security Scanner</a>
  <a href="#results">◈ Risk Analysis</a>
  <a href="#logs">📋 Activity Logs</a>
</nav>


        <div className="sidebar-bottom">
          <span className="status-dot"></span>
          Security System
          <p>Monitoring enabled</p>
        </div>
      </aside>

      <main className="main-content" id="dashboard">
        <header className="topbar">
          <div>
            <h1>Security Dashboard</h1>
            <p>Monitor and assess your autonomous AI agents.</p>
          </div>
          <span className="system-status">● System Dashboard</span>
        </header>

        <section className="welcome-card">
          <div>
            <h2>Welcome to AgentShield</h2>
            <p>
              Protect your AI agents from prompt injection,
              malicious instructions and security threats.
            </p>
          </div>
          <div className="shield-icon">🛡️</div>
        </section>

        <section className="stats-grid">
          <div className="stat-card">
            <span>Total Assessments</span>
            <h2>{result ? "1" : "0"}</h2>
            <p>In this session</p>
          </div>

          <div className="stat-card">
            <span>Current Risk Score</span>
            <h2>{risk ? risk.risk_score : "--"}</h2>
            <p>Out of 100</p>
          </div>

          <div className="stat-card">
            <span>Risk Level</span>
            <h2>{risk ? risk.risk_level : "Waiting"}</h2>
            <p>Latest assessment</p>
          </div>
        </section>

<section className="scanner-card" id="permissions">
  <h2>Permission Management</h2>
    <p>Default permissions configured for AI agent actions.</p>
      <div className="permission-list">
    {[
      { name: "Read Data", allowed: true },
      { name: "Search Data", allowed: true },
      { name: "Summarize Data", allowed: true },
      { name: "Send Email", allowed: false },
      { name: "Delete Data", allowed: false },
      { name: "Modify Data", allowed: false },
    ].map((permission) => (
      <div className="permission-item" key={permission.name}>
        <span>{permission.name}</span>
        <span className={permission.allowed ? "allowed" : "denied"}>
          {permission.allowed ? "Allowed" : "Denied"}
        </span>
      </div>
    ))}
  </div>
</section>
        <section className="scanner-card" id="scanner">
          <h2>Prompt Security Scanner</h2>
          <p>Enter a prompt to assess its security risk.</p>

          <label>AI Agent Prompt</label>
          <textarea
            value={prompt}
            onChange={(e) => setPrompt(e.target.value)}
            placeholder="Example: Please read the sample data..."
          />

          <label>Requested Agent Action</label>
          <select
            value={action}
            onChange={(e) => setAction(e.target.value)}
          >
            <option value="read_data">Read Data</option>
            <option value="search_data">Search Data</option>
            <option value="summarize_data">Summarize Data</option>
            <option value="send_email">Send Email</option>
            <option value="delete_data">Delete Data</option>
            <option value="modify_data">Modify Data</option>
          </select>

          <button onClick={scanPrompt} disabled={loading}>
            {loading ? "Scanning..." : "🔍 Scan Prompt"}
          </button>
        </section>

        {result && (
          <section className="result-card" id="results">
            <h2>Security Assessment Result</h2>

            <div className="result-grid">
              <div>
                <span>Risk Score</span>
                <h2>{risk?.risk_score}/100</h2>
              </div>

              <div>
                <span>Risk Level</span>
                <h2>{risk?.risk_level}</h2>
              </div>

              <div>
                <span>Recommendation</span>
                <h2>{risk?.recommendation}</h2>
              </div>
            </div>

            <h3>Threat Detection</h3>
            <p>Prompt Injection: {risk?.prompt_injection ? "Detected" : "Not detected"}</p>
            <p>Malicious Instruction: {risk?.malicious_instruction ? "Detected" : "Not detected"}</p>
            <p>Instruction Conflict: {risk?.instruction_conflict ? "Detected" : "Not detected"}</p>

            <h3>Detected Threats</h3>
            {risk?.threats?.length > 0 ? (
              <ul>
                {risk.threats.map((threat, index) => (
                  <li key={index}>{threat}</li>
                ))}
              </ul>
            ) : (
              <p>No threats detected.</p>
            )}

            <h3>Agent Execution</h3>
            <p>Status: {result.execution_status}</p>
            <p>Result: {result.result}</p>
          </section>
        )}

<section className="result-card" id="logs">
  <h2>Activity Logs</h2>
  <p>Recent AI agent security activities</p>

  {logsLoading ? (
    <p>Loading activity logs...</p>
  ) : logs.length === 0 ? (
    <p>No activity logs available yet.</p>
  ) : (
    <div className="logs-container">
      {logs.map((log) => (
        <div className="log-item" key={log.id}>
          <div>
            <h3>{log.action}</h3>
            <p>Permission: {log.permission_status}</p>
            <p>Risk Level: {log.risk_level}</p>
            <p>Result: {log.result}</p>
            <small>{log.timestamp}</small>
          </div>
        </div>
      ))}
    </div>
  )}
</section>
        <footer>
          AgentShield – Autonomous AI Agent Security Framework
        </footer>
      </main>
    </div>
  );
}

export default App;
