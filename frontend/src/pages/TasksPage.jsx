import { useState, useEffect } from "react";
import { taskService } from "../services/auth";
import TaskCard from "../components/TaskCard";
import TaskForm from "../components/TaskForm";
import LoadingSpinner from "../components/LoadingSpinner";
import "../styles/Tasks.css";

function TasksPage() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState(null);
  const [filter, setFilter] = useState("all");

  useEffect(() => {
    loadTasks();
  }, []);

  const loadTasks = async () => {
    try {
      setLoading(true);
      const data = await taskService.getTasks();
      setTasks(data);
      setError("");
    } catch (err) {
      setError(err.detail || "Failed to load tasks");
    } finally {
      setLoading(false);
    }
  };

  const handleAddTask = async (title, description) => {
    try {
      const newTask = await taskService.createTask(title, description);
      setTasks([newTask, ...tasks]);
      setShowForm(false);
      setError("");
    } catch (err) {
      setError(err.detail || "Failed to create task");
    }
  };

  const handleUpdateTask = async (taskId, title, description, status) => {
    try {
      const updatedTask = await taskService.updateTask(
        taskId,
        title || undefined,
        description || undefined,
        status !== undefined ? status : undefined
      );
      setTasks(tasks.map((t) => (t.id === taskId ? updatedTask : t)));
      setEditingTask(null);
      setError("");
    } catch (err) {
      setError(err.detail || "Failed to update task");
    }
  };

  const handleDeleteTask = async (taskId) => {
    if (window.confirm("Are you sure you want to delete this task?")) {
      try {
        await taskService.deleteTask(taskId);
        setTasks(tasks.filter((t) => t.id !== taskId));
        setError("");
      } catch (err) {
        setError(err.detail || "Failed to delete task");
      }
    }
  };

  const handleToggleStatus = async (task) => {
    try {
      const updatedTask = await taskService.updateTask(
        task.id,
        undefined,
        undefined,
        !task.status
      );
      setTasks(tasks.map((t) => (t.id === task.id ? updatedTask : t)));
      setError("");
    } catch (err) {
      setError(err.detail || "Failed to update task");
    }
  };

  const getFilteredTasks = () => {
    if (filter === "completed") return tasks.filter((t) => t.status);
    if (filter === "active") return tasks.filter((t) => !t.status);
    return tasks;
  };

  const filteredTasks = getFilteredTasks();

  if (loading) return <LoadingSpinner />;

  return (
    <div className="tasks-container">
      <div className="tasks-header">
        <h1>My Tasks</h1>
        <button
          className="btn btn-primary"
          onClick={() => setShowForm(!showForm)}
        >
          {showForm ? "Cancel" : "+ Add Task"}
        </button>
      </div>

      {error && <div className="alert alert-error">{error}</div>}

      {showForm && (
        <TaskForm
          onSubmit={handleAddTask}
          onCancel={() => setShowForm(false)}
        />
      )}

      {editingTask && (
        <TaskForm
          task={editingTask}
          onSubmit={(title, description) => {
            handleUpdateTask(editingTask.id, title, description);
          }}
          onCancel={() => setEditingTask(null)}
          isEditing
        />
      )}

      <div className="filter-buttons">
        <button
          className={`btn ${filter === "all" ? "btn-primary" : "btn-secondary"}`}
          onClick={() => setFilter("all")}
        >
          All ({tasks.length})
        </button>
        <button
          className={`btn ${filter === "active" ? "btn-primary" : "btn-secondary"}`}
          onClick={() => setFilter("active")}
        >
          Active ({tasks.filter((t) => !t.status).length})
        </button>
        <button
          className={`btn ${filter === "completed" ? "btn-primary" : "btn-secondary"}`}
          onClick={() => setFilter("completed")}
        >
          Completed ({tasks.filter((t) => t.status).length})
        </button>
      </div>

      <div className="tasks-list">
        {filteredTasks.length === 0 ? (
          <div className="empty-state">
            <p>No tasks found. Create one to get started!</p>
          </div>
        ) : (
          filteredTasks.map((task) => (
            <TaskCard
              key={task.id}
              task={task}
              onToggleStatus={() => handleToggleStatus(task)}
              onEdit={() => setEditingTask(task)}
              onDelete={() => handleDeleteTask(task.id)}
            />
          ))
        )}
      </div>
    </div>
  );
}

export default TasksPage;
