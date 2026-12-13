import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../../services/api";
import "../../components/AuthForm.css";

export default function AdminLogin() {
  const navigate = useNavigate();
  const [form, setForm] = useState({ email: "", password: "" });
  const [error, setError] = useState("");

  const submit = async (e) => {
    e.preventDefault();
    try {
      localStorage.removeItem("token");
      const { access_token } = await api("/auth/login", form);
      localStorage.setItem("token", access_token);
      const user = await api("/auth/me");
      if (user.role !== "admin") {
        localStorage.removeItem("token");
        throw new Error("This is not an admin account");
      }
      navigate("/admin/dashboard");
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="ax">
      <div className="ax-enter" style={{ maxWidth: 420 }}>
        <div className="ax-card" style={{ gridTemplateColumns: "1fr" }}>
          <form onSubmit={submit}>
            <h2>Admin Login</h2>
            {["email", "password"].map((f) => (
              <input key={f} type={f} placeholder={f} required
                onChange={(e) => setForm({ ...form, [f]: e.target.value })} />
            ))}
            {error && <p className="ax-error">{error}</p>}
            <button>Login</button>
          </form>
        </div>
      </div>
    </div>
  );
}