import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import './App.css';

function App() {
  return (
    <Router>
      <Layout>
        <div className="app-content">
          <Routes>
            <Route path="/" element={<h1>Welcome to League Tracker</h1>} />
            <Route path="/leagues" element={<h1>Leagues Page</h1>} />
            <Route path="/players" element={<h1>Players Page</h1>} />
            <Route path="/matches" element={<h1>Matches Page</h1>} />
            <Route path="/settings" element={<h1>Settings Page</h1>} />
          </Routes>
        </div>
      </Layout>
    </Router>
  );
}

export default App
