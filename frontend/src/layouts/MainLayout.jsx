import { useState } from "react";
import { useNavigate } from "react-router-dom";
import "../styles/MainLayout.css";

function MainLayout({ children, onLogout }) {
  const navigate = useNavigate();
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const username = localStorage.getItem("username");

  const handleLogout = () => {
    if (window.confirm("Are you sure you want to logout?")) {
      onLogout();
      navigate("/login");
    }
  };

  return (
    <div className="layout-container">
      {/* Navbar */}
      <nav className="navbar">
        <div className="navbar-left">
          <button
            className="toggle-sidebar-btn"
            onClick={() => setSidebarOpen(!sidebarOpen)}
            title="Toggle sidebar"
          >
            ☰
          </button>
          <h1 className="navbar-title">Task Manager</h1>
        </div>

        <div className="navbar-right">
          <div className="user-info">
            <span>👤 {username}</span>
          </div>
          <button className="btn btn-logout" onClick={handleLogout}>
            Logout
          </button>
        </div>
      </nav>

      <div className="layout-body">
        {/* Sidebar */}
        <aside className={`sidebar ${sidebarOpen ? "open" : "closed"}`}>
          <div className="sidebar-content">
            <nav className="sidebar-nav">
              <ul>
                <li>
                  <a
                    href="/"
                    onClick={(e) => {
                      e.preventDefault();
                      navigate("/");
                    }}
                    className="nav-link"
                  >
                    📊 Dashboard
                  </a>
                </li>
                <li>
                  <a
                    href="/tasks"
                    onClick={(e) => {
                      e.preventDefault();
                      navigate("/tasks");
                    }}
                    className="nav-link"
                  >
                    ✓ My Tasks
                  </a>
                </li>
                <li>
                  <a
                    href="/profile"
                    onClick={(e) => {
                      e.preventDefault();
                      navigate("/profile");
                    }}
                    className="nav-link"
                  >
                    👤 Profile
                  </a>
                </li>
              </ul>
            </nav>
          </div>
        </aside>

        {/* Main Content */}
        <main className="main-content">
          {children}
        </main>
      </div>
    </div>
  );
}

export default MainLayout;
