import { useState } from "react";
import "../styles/Components.css";

function TaskCard({ task, onToggleStatus, onEdit, onDelete }) {
  const [showActions, setShowActions] = useState(false);

  return (
    <div className={`task-card ${task.status ? "completed" : ""}`}>
      <div className="task-header">
        <div className="task-checkbox">
          <input
            type="checkbox"
            checked={task.status}
            onChange={onToggleStatus}
            className="checkbox"
          />
        </div>
        <h3 className="task-title">{task.title}</h3>
      </div>

      {task.description && (
        <p className="task-description">{task.description}</p>
      )}

      <div className="task-footer">
        <span className={`task-status ${task.status ? "completed" : "pending"}`}>
          {task.status ? "✓ Completed" : "⏱ Pending"}
        </span>

        <div className="task-actions">
          <button
            className="btn-icon"
            onClick={() => setShowActions(!showActions)}
            title="More actions"
          >
            ⋮
          </button>

          {showActions && (
            <div className="action-menu">
              <button onClick={onEdit} className="action-btn edit">
                Edit
              </button>
              <button onClick={onDelete} className="action-btn delete">
                Delete
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default TaskCard;
