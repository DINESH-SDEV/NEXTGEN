import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { api } from "../services/api";
import "./AuthForm.css";

const labels = {
  name: "Full name", email: "Email", password: "Password",
  degree: "Degree", skills: "Skills (Python, React)", location: "Location",
  company_name: "Company name", industry: "Industry",
  description: "Description", website: "Website (optional)",
};

export default function AuthForm({ role, mode }) {
  const navigate = useNavigate();
  const [form, setForm] = useState({});
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const isLogin = mode === "login";
  const isStudent = role === "student";

  const extra = isStudent
    ? ["degree", "skills", "location"]
    : ["company_name", "industry", "description", "website"];
  const fields = isLogin ? ["email", "password"] : ["name", "email", "password", ...extra];

  const tilt = (e) => {
    const box = e.currentTarget.getBoundingClientRect();
    const x = (e.clientX - box.left) / box.width - 0.5;
    const y = (e.clientY - box.top) / box.height - 0.5;
    e.currentTarget.style.transform = `rotateY(${x * 8}deg) rotateX(${-y * 8}deg)`;
  };

  const submit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);
    try {
      if (isLogin) {
        localStorage.removeItem("token");
        const { access_token } = await api("/auth/login", form);
        localStorage.setItem("token", access_token);
        const user = await api("/auth/me");
        if (user.role !== role) {
          localStorage.removeItem("token");
          throw new Error(`This is not a ${role} account`);
        }
        navigate(`/${role}/dashboard`);
      } else {
        const data = Object.fromEntries(fields.map((f) => [f, form[f] || ""]));
        await api(`/auth/${role}/register`, data);
        navigate(`/${role}/login`);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={`ax ${role}`}>
      <i className="ax-shape one" />
      <i className="ax-shape two" />
      <i className="ax-shape three" />

      <div className="ax-enter">
        <div className="ax-card" onMouseMove={tilt} onMouseLeave={(e) => (e.currentTarget.style.transform = "")}>
          <div className="ax-side">
            <h1>{isStudent ? "Build your future." : "Find new talent."}</h1>
            <p>{isStudent ? "Match your skills with real startup projects." : "Publish projects and meet skilled students."}</p>
          </div>

          <form onSubmit={submit}>
            <h2>{isStudent ? "Student" : "Startup"} {isLogin ? "Login" : "Register"}</h2>
            {fields.map((f, i) => (
              <input
                key={f}
                style={{ animationDelay: `${0.2 + i * 0.07}s` }}
                type={f === "email" || f === "password" ? f : "text"}
                placeholder={labels[f]}
                required={f !== "website"}
                onChange={(e) => setForm({ ...form, [f]: e.target.value })}
              />
            ))}
            {error && <p className="ax-error">{error}</p>}
            <button disabled={loading}>{loading ? "Please wait..." : isLogin ? "Login" : "Register"}</button>
            <Link to={`/${role}/${isLogin ? "register" : "login"}`}>
              {isLogin ? "Create an account" : "Already registered? Login"}
            </Link>
          </form>
        </div>
      </div>
    </div>
  );
}