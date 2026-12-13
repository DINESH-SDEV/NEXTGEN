import { useEffect, useState } from "react";
import { api } from "../services/api";

const empty = { title: "", opportunity_type: "Project", description: "", required_skills: "", location: "", duration: "", stipend: "" };

export default function StartupOpportunities() {
  const [items, setItems] = useState([]);
  const [applicants, setApplicants] = useState({});
  const [choices, setChoices] = useState({});
  const [saved, setSaved] = useState({});
  const [form, setForm] = useState(empty);
  const [message, setMessage] = useState("");

  const load = async () => {
    const me = await api("/startups/profile");
    const all = await api("/opportunities/");
    setItems(all.filter((o) => o.startup_id === me.id));
  };

  const run = async (task) => {
    try {
      await task();
    } catch (err) {
      setMessage(err.message);
      alert(err.message);
    }
  };

  useEffect(() => {
    if (localStorage.getItem("token")) run(load);
  }, []);

  const post = (e) => {
    e.preventDefault();
    run(async () => {
      const data = await api("/opportunities/", form);
      setMessage(data.message);
      setForm(empty);
      await load();
    });
  };

  const view = (id) =>
    run(async () => {
      const list = await api(`/applications/opportunity/${id}/applicants`);
      setApplicants((old) => ({ ...old, [id]: list }));
    });

  const submitStatus = (oppId, app) =>
    run(async () => {
      const status = choices[app.id] || app.status;
      await api(`/applications/${app.id}/status`, { status }, "PUT");
      await view(oppId);
      setSaved((old) => ({ ...old, [app.id]: true }));
    });

  return (
    <div className="dash">
      <form onSubmit={post}>
        <h3>Post an Opportunity</h3>
        {Object.keys(empty).map((f) => (
          <label key={f}>
            {f.replace("_", " ")}
            {f === "opportunity_type" ? (
              <select value={form[f]} onChange={(e) => setForm({ ...form, [f]: e.target.value })}>
                <option>Project</option>
                <option>Internship</option>
              </select>
            ) : (
              <input
                value={form[f]}
                required={f !== "duration" && f !== "stipend"}
                onChange={(e) => setForm({ ...form, [f]: e.target.value })}
              />
            )}
          </label>
        ))}
        <button>Publish</button>
        {message && <p>{message}</p>}
      </form>

      <h3>My Opportunities</h3>
      {items.map((o) => (
        <div className="item" key={o.id}>
          <h3>{o.title}</h3>
          <p>Skills: {o.required_skills}</p>
          <button onClick={() => view(o.id)}>View applicants</button>
          {applicants[o.id]?.length === 0 && <p>No applicants yet.</p>}
          {applicants[o.id]?.map((a) => (
            <div key={a.id}>
              <p>Student #{a.student_id}</p>
              <select
                value={choices[a.id] || a.status}
                onChange={(e) => {
                  setChoices({ ...choices, [a.id]: e.target.value });
                  setSaved({ ...saved, [a.id]: false });
                }}
              >
                {["Pending", "Shortlisted", "Selected", "Rejected"].map((s) => <option key={s}>{s}</option>)}
              </select>{" "}
              <button onClick={() => submitStatus(o.id, a)}>Submit</button>
              {saved[a.id] && <p>✅ Status saved</p>}
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}