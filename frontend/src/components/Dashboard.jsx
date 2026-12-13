import { useEffect, useState } from "react";
import { Link, Navigate, useNavigate } from "react-router-dom";
import { api } from "../services/api";

const config = {
  student: { url: "/students", fields: ["degree", "skills", "location"] },
  startup: { url: "/startups", fields: ["company_name", "industry", "description", "website"] },
};

export default function Dashboard({ role }) {
  const { url, fields } = config[role];
  const navigate = useNavigate();
  const [form, setForm] = useState(null);
  const [name, setName] = useState("");
  const [message, setMessage] = useState("");

  useEffect(() => {
    if (!localStorage.getItem("token")) return;
    api(`${url}/dashboard`)
      .then((data) => {
        setName(data.student_name || data.startup_name);
        setForm(Object.fromEntries(fields.map((f) => [f, [data[f]].flat().join(", ")])));
      })
      .catch((err) => setMessage(err.message));
  }, [url, fields]);

  if (!localStorage.getItem("token")) return <Navigate to={`/${role}/login`} replace />;

  const save = async (e) => {
    e.preventDefault();
    try {
      const data = await api(`${url}/profile`, form, "PUT");
      setMessage(data.message);
    } catch (err) {
      setMessage(err.message);
    }
  };

  const logout = () => {
    localStorage.removeItem("token");
    navigate(`/${role}/login`);
  };

  return (
    <div className="dash">
      <div className="dash-head">
        <h1>Welcome {name}</h1>
        <button onClick={logout}>Logout</button>
      </div>

      {role === "student" && (
        <div className="dash-links">
          <Link to="/student/opportunities">Explore Opportunities →</Link>
          <Link to="/student/skill-gap">AI Skill Gap →</Link>
        </div>
      )}

      {message && <p>{message}</p>}

      {form && (
        <form onSubmit={save}>
          <h3>My Profile</h3>
          {fields.map((f) => (
            <label key={f}>
              {f.replace("_", " ")}
              <input value={form[f]} onChange={(e) => setForm({ ...form, [f]: e.target.value })} />
            </label>
          ))}
          <button>Save changes</button>
        </form>
      )}
    </div>
  );
}