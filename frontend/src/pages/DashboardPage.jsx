import { useState, useEffect } from "react";
import { taskService } from "../services/auth";
import LoadingSpinner from "../components/LoadingSpinner";
import "../styles/Dashboard.css";

function DashboardPage() {
  const [stats, setStats] = useState({
    total_tasks: 0,
    completed_tasks: 0,
    active_tasks: 0,
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    loadStats();
  }, []);

  const loadStats = async () => {
    try {
      setLoading(true);
      const data = await taskService.getDashboardStats();
      setStats(data);
      setError("");
    } catch (err) {
      setError(err.detail || "Failed to load dashboard");
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <LoadingSpinner />;

  return (
    <div className="dashboard-container">
      <h1>Dashboard</h1>

      {error && <div className="alert alert-error">{error}</div>}

      <div className="stats-grid">
        <div className="stat-card total">
          <div className="stat-icon">📊</div>
          <div className="stat-content">
            <h3>Total Tasks</h3>
            <p className="stat-number">{stats.total_tasks}</p>
          </div>
        </div>

        <div className="stat-card active">
          <div className="stat-icon">⚡</div>
          <div className="stat-content">
            <h3>Active Tasks</h3>
            <p className="stat-number">{stats.active_tasks}</p>
          </div>
        </div>

        <div className="stat-card completed">
          <div className="stat-icon">✅</div>
          <div className="stat-content">
            <h3>Completed Tasks</h3>
            <p className="stat-number">{stats.completed_tasks}</p>
          </div>
        </div>
      </div>

      <div className="progress-section">
        <h2>Progress</h2>
        <div className="progress-bar">
          <div
            className="progress-fill"
            style={{
              width:
                stats.total_tasks > 0
                  ? `${(stats.completed_tasks / stats.total_tasks) * 100}%`
                  : "0%",
            }}
          ></div>
        </div>
        <p className="progress-text">
          {stats.total_tasks > 0
            ? `${Math.round((stats.completed_tasks / stats.total_tasks) * 100)}% Complete`
            : "No tasks yet"}
        </p>
      </div>

      <div className="welcome-section">
        <h2>Welcome to Student Task Manager!</h2>
        <p>Start managing your tasks by going to the Tasks page to add, edit, or complete tasks.</p>
      </div>
    </div>
  );
}

export default DashboardPage;
