
import { useState } from "react";

const navigationItems = [
  { label: "Overview", icon: "▦" },
  { label: "Flow Analytics", icon: "◷" },
  { label: "Activity Timeline", icon: "⌁" },
  { label: "Interruptions", icon: "⚡" },
  { label: "Context Switching", icon: "⇄" },
];

export default function Sidebar() {
  const [activeItem, setActiveItem] = useState("Overview");

  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <div className="brand-icon">C</div>
        <span>CogniStream</span>
      </div>

      <p className="sidebar-section-title">WORKSPACE</p>

      <nav className="sidebar-navigation">
        {navigationItems.map((item) => (
          <button
            key={item.label}
            className={`nav-item ${
              activeItem === item.label ? "active" : ""
            }`}
            onClick={() => setActiveItem(item.label)}
          >
            <span className="nav-icon">{item.icon}</span>
            <span>{item.label}</span>
          </button>
        ))}
      </nav>

      <div className="sidebar-bottom">
        <button className="nav-item">
          <span className="nav-icon">⚙</span>
          Settings
        </button>
        <div className="sidebar-user">
          <div className="user-avatar">S</div>
          <div>
            <strong>Shobha</strong>
            <small>Developer</small>
          </div>
        </div>
      </div>
    </aside>
  );
}
