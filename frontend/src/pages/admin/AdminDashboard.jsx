import { useEffect, useState } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import { api } from "../../services/api";

export default function AdminDashboard() {
  const navigate = useNavigate();
  const [users, setUsers] = useState([]);
  const [items, setItems] = useState([]);
  const [error, setError] = useState("");

  const load = async () => {
    try {
      setUsers(await api("/admin/users"));
      setItems(await api("/opportunities/"));
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => { load(); }, []);

  if (!localStorage.getItem("token")) return <Navigate to="/admin/login" replace />;

  const act = async (path, method) => {
    try {
      setError("");
      await api(path, undefined, method);
      await load();
    } catch (err) {
      setError(err.message);
    }
  };

  const logout = () => {
    localStorage.removeItem("token");
    navigate("/admin/login");
  };

  return (
    <div className="dash">
      <div className="dash-head">
        <h1>Admin Dashboard</h1>
        <button onClick={logout}>Logout</button>
      </div>
      {error && <p className="error">{error}</p>}

      <h3>Users</h3>
      {users.map((u) => (
        <div className="item" key={u.id}>
          <p><b>{u.name}</b> ({u.role}) · {u.email}</p>
          {u.verified && <span style={{ color: "#16a34a" }}>Verified ✓</span>}
          <button onClick={() => act(`/admin/users/${u.id}/${u.verified ? "unverify" : "verify"}`, "PUT")}>
            {u.verified ? "Unverify" : "Verify"}
          </button>
        </div>
      ))}

      <h3>Project Moderation</h3>
      {items.map((o) => (
        <div className="item" key={o.id}>
          <p><b>{o.title}</b> · {o.required_skills}</p>
          <button onClick={() => window.confirm("Remove this opportunity?") && act(`/admin/opportunities/${o.id}`, "DELETE")}>
            Remove
          </button>
        </div>
      ))}
    </div>
  );
}