
import DashboardLayout from "./components/layout/DashboardLayout";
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
    </DashboardLayout>
  );
}

export default App;
