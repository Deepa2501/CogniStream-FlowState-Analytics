
import DashboardLayout from "./components/layout/DashboardLayout";
import KPICard from "./components/dashboard/KPICard";
import mockKPIData from "./data/mockKPIData";
import "./App.css";

function App() {
  return (
    <DashboardLayout>
      <div className="welcome-section">
        <h2>Welcome to CogniStream 👋</h2>
        <p>
          Your developer workflow intelligence dashboard is ready.
        </p>
      </div>

      <section className="kpi-section">
        <div className="section-heading">
          <h2>Workflow Overview</h2>
          <p>Today's developer activity at a glance</p>
        </div>

        <div className="kpi-grid">
          {mockKPIData.map((item) => (
            <KPICard
              key={item.id}
              title={item.title}
              value={item.value}
              subtitle={item.subtitle}
              icon={item.icon}
              trend={item.trend}
            />
          ))}
        </div>

        <p className="demo-notice">
          * Demo data for preview purposes only.
        </p>
      </section>
    </DashboardLayout>
  );
}

export default App;
