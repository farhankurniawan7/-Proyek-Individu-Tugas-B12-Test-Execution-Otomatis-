import { useState, useEffect } from "react";
import { userService } from "../services/auth";
import ProfileForm from "../components/ProfileForm";
import LoadingSpinner from "../components/LoadingSpinner";
import "../styles/Profile.css";

function ProfilePage() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [isEditing, setIsEditing] = useState(false);

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    try {
      setLoading(true);
      const data = await userService.getProfile();
      setUser(data);
      setError("");
    } catch (err) {
      setError(err.detail || "Failed to load profile");
    } finally {
      setLoading(false);
    }
  };

  const handleUpdateProfile = async (username, email) => {
    try {
      const updatedUser = await userService.updateProfile(username, email);
      setUser(updatedUser);
      setIsEditing(false);
      setError("");
    } catch (err) {
      setError(err.detail || "Failed to update profile");
    }
  };

  if (loading) return <LoadingSpinner />;

  if (!user) return <div className="alert alert-error">Failed to load profile</div>;

  return (
    <div className="profile-container">
      <h1>My Profile</h1>

      {error && <div className="alert alert-error">{error}</div>}

      {!isEditing ? (
        <div className="profile-view">
          <div className="profile-card">
            <div className="profile-avatar">
              <div className="avatar-placeholder">
                {user.username.charAt(0).toUpperCase()}
              </div>
            </div>

            <div className="profile-info">
              <div className="info-group">
                <label>Username</label>
                <p>{user.username}</p>
              </div>

              <div className="info-group">
                <label>Email</label>
                <p>{user.email}</p>
              </div>

              <div className="info-group">
                <label>Member Since</label>
                <p>{new Date(user.created_at).toLocaleDateString()}</p>
              </div>
            </div>
          </div>

          <button
            className="btn btn-primary"
            onClick={() => setIsEditing(true)}
          >
            Edit Profile
          </button>
        </div>
      ) : (
        <ProfileForm
          user={user}
          onSubmit={handleUpdateProfile}
          onCancel={() => setIsEditing(false)}
        />
      )}
    </div>
  );
}

export default ProfilePage;
