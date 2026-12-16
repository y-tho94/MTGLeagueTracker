import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import Home from './pages/Home';
import './App.css';

// Simple authentication check
const isAuthenticated = async () => {
  try {
    const response = await fetch('/api/auth/token', { credentials: 'include' });
    if (!response.ok) return false;
    const data = await response.json();
    return !!data.token;
  } catch (e) {
    console.error('Auth check failed:', e);
    return false;
  }
};

// Protected route component
const ProtectedRoute = ({ children }) => {
  const [auth, setAuth] = React.useState(null);
  React.useEffect(() => {
    isAuthenticated().then(setAuth);
  }, []);
  if (auth === null) return null; // loading
  return auth ? children : <Navigate to="/login" />;
};

function App() {
  return (
    <Router>
      <div className="app-container">
        <Routes>
          <Route path="/login" element={<Home />} />
          <Route path="/" element={
            <ProtectedRoute>
              <Layout>
                <div className="app-content">
                  <h1>Welcome to League Tracker</h1>
                </div>
              </Layout>
            </ProtectedRoute>
          } />
          <Route path="/leagues" element={
            <ProtectedRoute>
              <Layout>
                <div className="app-content">
                  <h1>Leagues Page</h1>
                </div>
              </Layout>
            </ProtectedRoute>
          } />
          <Route path="/players" element={
            <ProtectedRoute>
              <Layout>
                <div className="app-content">
                  <h1>Players Page</h1>
                </div>
              </Layout>
            </ProtectedRoute>
          } />
          <Route path="/matches" element={
            <ProtectedRoute>
              <Layout>
                <div className="app-content">
                  <h1>Matches Page</h1>
                </div>
              </Layout>
            </ProtectedRoute>
          } />
          <Route path="/settings" element={
            <ProtectedRoute>
              <Layout>
                <div className="app-content">
                  <h1>Settings Page</h1>
                </div>
              </Layout>
            </ProtectedRoute>
          } />
        </Routes>
      </div>
    </Router>
  );
}

export default App;

