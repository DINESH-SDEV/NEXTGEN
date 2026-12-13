import Dashboard from "../../components/Dashboard";
import StartupOpportunities from "../../components/StartupOpportunities";

export default function StartupDashboard() {
  return (
    <div className="startup">
      <Dashboard role="startup" />
      <StartupOpportunities />
    </div>
  );
}