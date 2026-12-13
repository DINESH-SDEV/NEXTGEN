import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import Landing from "./pages/public/Landing";
import StudentRegister from "./pages/student/StudentRegister";
import StudentLogin from "./pages/student/StudentLogin";
import StudentDashboard from "./pages/student/StudentDashboard";
import Opportunities from "./pages/student/Opportunities";
import SkillGap from "./pages/student/SkillGap";
import StartupRegister from "./pages/startup/StartupRegister";
import StartupLogin from "./pages/startup/StartupLogin";
import StartupDashboard from "./pages/startup/StartupDashboard";
import AdminLogin from "./pages/admin/AdminLogin";
import AdminDashboard from "./pages/admin/AdminDashboard";

const routes = [
  ["/", Landing],
  ["/student/register", StudentRegister],
  ["/student/login", StudentLogin],
  ["/student/dashboard", StudentDashboard],
  ["/student/opportunities", Opportunities],
  ["/student/skill-gap", SkillGap],
  ["/startup/register", StartupRegister],
  ["/startup/login", StartupLogin],
  ["/startup/dashboard", StartupDashboard],
  ["/admin/login", AdminLogin],
  ["/admin/dashboard", AdminDashboard],
];

function AnimatedRoutes() {
  const location = useLocation();

  return (
    <div className="page" key={location.pathname}>
      <Routes location={location}>
        {routes.map(([path, Page]) => (
          <Route key={path} path={path} element={<Page />} />
        ))}
      </Routes>
    </div>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <nav className="navbar">
        <Link to="/"><b>NEXTGEN</b></Link>
        <div>
          <Link to="/student/login">Student Login</Link>
          <Link to="/startup/login">Startup Login</Link>
          <Link to="/admin/login">Admin</Link>
        </div>
      </nav>
      <AnimatedRoutes />
    </BrowserRouter>
  );
}