import api from "./api";

export const authService = {
  register: async (username, email, password) => {
    try {
      const response = await api.post("/api/auth/register", {
        username,
        email,
        password,
      });
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Registration failed" };
    }
  },

  login: async (username, password) => {
    try {
      const response = await api.post("/api/auth/login", {
        username,
        password,
      });
      
      // Store token and user info
      localStorage.setItem("access_token", response.data.access_token);
      localStorage.setItem("user_id", response.data.user_id);
      localStorage.setItem("username", response.data.username);
      
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Login failed" };
    }
  },

  logout: () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("user_id");
    localStorage.removeItem("username");
  },
};

export const userService = {
  getProfile: async () => {
    try {
      const response = await api.get("/api/users/me");
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to get profile" };
    }
  },

  updateProfile: async (username, email) => {
    try {
      const response = await api.put("/api/users/me", {
        username,
        email,
      });
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to update profile" };
    }
  },
};

export const taskService = {
  getTasks: async () => {
    try {
      const response = await api.get("/api/tasks");
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to get tasks" };
    }
  },

  getTask: async (taskId) => {
    try {
      const response = await api.get(`/api/tasks/${taskId}`);
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to get task" };
    }
  },

  createTask: async (title, description) => {
    try {
      const response = await api.post("/api/tasks", {
        title,
        description,
      });
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to create task" };
    }
  },

  updateTask: async (taskId, title, description, status) => {
    try {
      const response = await api.put(`/api/tasks/${taskId}`, {
        title: title || undefined,
        description: description || undefined,
        status: status !== undefined ? status : undefined,
      });
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to update task" };
    }
  },

  deleteTask: async (taskId) => {
    try {
      const response = await api.delete(`/api/tasks/${taskId}`);
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to delete task" };
    }
  },

  getDashboardStats: async () => {
    try {
      const response = await api.get("/api/tasks/dashboard/stats");
      return response.data;
    } catch (error) {
      throw error.response?.data || { detail: "Failed to get dashboard stats" };
    }
  },
};
