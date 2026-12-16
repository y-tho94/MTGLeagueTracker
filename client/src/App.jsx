import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import Home from './pages/Home';
import './App.css';

// Simple authentication check
const getToken = async () => {
  // Check local storage for token and expiry
  const cached = localStorage.getItem('userToken');
  if (cached) {
    try {
      const parsed = JSON.parse(cached);
      const now = Date.now();
      if (parsed.expiry && now < parsed.expiry) {
        return parsed.token;
      }
    } catch (e) {
      console.error('Error parsing cached token:', e);
    }
  }
  // Token missing or expired – fetch new one
  try {
    const response = await fetch(`http://localhost:5000/api/auth/discord/token`, { credentials: 'include' });
    if (!response.ok) return null;
    const data = await response.json();
    // Assume API returns token and expires_in seconds
    const expiry = Date.now() + (data.expires_in * 1000);
    localStorage.setItem('userToken', JSON.stringify({token: data.token, expiry}));
    localStorage.setItem('refreshToken', JSON.stringify({refresh_token: data.refresh_token}));
    return data.token;
  } catch (e) {
    console.error('Token fetch failed:', e);
    return null;
  }
};

const isAuthenticated = async () => {
  const token = await getToken();
  return !!token;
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

