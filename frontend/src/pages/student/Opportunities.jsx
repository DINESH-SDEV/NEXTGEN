import { useEffect, useState } from "react";
import { Link, Navigate } from "react-router-dom";
import { api } from "../../services/api";

export default function Opportunities() {
  const [items, setItems] = useState([]);
  const [applied, setApplied] = useState({});
  const [message, setMessage] = useState("");

  const load = async () => {
    try {
      setItems(await api("/opportunities/"));
      const mine = await api("/applications/my-applications");
      setApplied(Object.fromEntries(mine.map((a) => [a.opportunity_id, a.status])));
    } catch (err) {
      setMessage(err.message);
    }
  };

  useEffect(() => { load(); }, []);

  if (!localStorage.getItem("token")) return <Navigate to="/student/login" replace />;

  const apply = async (id) => {
    try {
      await api("/applications/", { opportunity_id: id });
      await load();
    } catch (err) {
      setMessage(err.message);
    }
  };

  return (
    <div className="dash">
      <Link to="/student/dashboard">← Dashboard</Link>
      <h1>Opportunities</h1>
      {message && <p className="error">{message}</p>}
      {items.length === 0 && <p>No opportunities yet.</p>}
      {items.map((o) => (
        <div className="item" key={o.id}>
          <h3>{o.title}</h3>
          <p>{o.opportunity_type} · {o.location} {o.duration && `· ${o.duration}`} {o.stipend && `· ${o.stipend}`}</p>
          <p>{o.description}</p>
          <p>Skills: {o.required_skills}</p>
          <button disabled={o.id in applied} onClick={() => apply(o.id)}>
            {applied[o.id] ? `Applied: ${applied[o.id]}` : "Apply"}
          </button>
        </div>
      ))}
    </div>
  );
}