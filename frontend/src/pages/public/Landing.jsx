import { useEffect } from "react";
import { Link } from "react-router-dom";
import "./Landing.css";

const floating = [
  ["Skill Matching", "AI powered", "4%", "12%"],
  ["Internships", "Real experience", "6%", "68%"],
  ["Mentorship", "Career growth", "83%", "14%"],
  ["Portfolio", "Verified work", "81%", "66%"],
];

const roles = [
  ["Students", "Build your profile, apply to projects, complete milestones and showcase approved work."],
  ["Startups", "Publish projects, set required skills, review applications and give feedback."],
  ["Administrators", "Verify users and moderate projects to keep the platform trusted."],
];

const features = [
  ["AI Recommendations", "Explainable project suggestions based on your skills."],
  ["Skill-Gap Analysis", "Know which skills to learn first."],
  ["Career Roadmap", "A personalised path from learning to industry."],
];

const keywords = ["Artificial Intelligence", "Student–Startup Collaboration", "Skill Matching", "Project Marketplace", "Career Development", "Skill-Gap Analysis", "React.js", "FastAPI", "PostgreSQL"];

function Section({ title, items }) {
  return (
    <section className="lp-section">
      <h2>{title}</h2>
      <div className="lp-grid">
        {items.map(([name, text]) => (
          <div className="lp-card reveal" key={name}>
            <h3>{name}</h3>
            <p>{text}</p>
          </div>
        ))}
      </div>
    </section>
  );
}

export default function Landing() {
  useEffect(() => {
    const observer = new IntersectionObserver((entries) =>
      entries.forEach((e) => e.isIntersecting && e.target.classList.add("show"))
    );
    document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));
    return () => observer.disconnect();
  }, []);

  const tilt = (e) => {
    const x = e.clientX / window.innerWidth - 0.5;
    const y = e.clientY / window.innerHeight - 0.5;
    e.currentTarget.style.setProperty("--ry", `${x * 10}deg`);
    e.currentTarget.style.setProperty("--rx", `${-y * 10}deg`);
  };

  return (
    <div className="lp">
      <section className="lp-hero" onMouseMove={tilt}>
        <div className="lp-scene">
          {floating.map(([title, sub, left, top], i) => (
            <div className="lp-tile" key={title} style={{ left, top, animationDelay: `-${i * 1.5}s` }}>
              <strong>{title}</strong>
              <span>{sub}</span>
            </div>
          ))}
        </div>

        <div className="lp-content">
          <h1>Learn skills.<br /><em>Build futures.</em></h1>
          <p>NEXTGEN is an AI-powered platform connecting students with startups through real-world projects.</p>
          <div className="lp-actions">
            <Link className="lp-btn dark" to="/student/register">I am a Student →</Link>
            <Link className="lp-btn" to="/startup/register">I am a Startup</Link>
          </div>
        </div>
      </section>

      <Section title="Who it is for" items={roles} />
      <Section title="Powered by AI" items={features} />

      <footer className="lp-footer">
        {keywords.map((word) => <span key={word}>{word}</span>)}
      </footer>
    </div>
  );
}