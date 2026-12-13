import { useEffect, useState } from "react";
import { Link, Navigate } from "react-router-dom";
import { api } from "../../services/api";

export default function SkillGap() {
  const [results, setResults] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api("/matching/opportunities").then(setResults).catch((err) => setError(err.message));
  }, []);

  if (!localStorage.getItem("token")) return <Navigate to="/student/login" replace />;

  return (
    <div className="dash">
      <Link to="/student/dashboard">← Dashboard</Link>
      <h1>AI Matching and Skill Gap</h1>
      {error && <p className="error">{error}</p>}
      {!results && !error && <p>Loading...</p>}
      {results?.length === 0 && <p>No opportunities to match yet.</p>}
      {results?.map((r) => (
        <div className="item" key={r.opportunity_id}>
          <h3>{r.opportunity_title}</h3>
          <p><b>{r.match_percentage}%</b> · {r.match_category}</p>
          <div className="bar"><div style={{ width: `${r.match_percentage}%` }} /></div>
          <p>You have: {r.matched_skills.join(", ") || "none yet"}</p>
          <p>Missing: {r.missing_skills.join(", ") || "nothing"}</p>
          {r.learning_recommendations.map((l) => (
            <p key={l.skill}>📘 {l.recommendation}</p>
          ))}
        </div>
      ))}
    </div>
  );
}