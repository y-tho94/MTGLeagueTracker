import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import Home from './pages/Home.jsx';
import { useUser } from './hooks/useUser';
import Login from './pages/Login';
import './App.css';
import { isAuthenticated } from './services/discordAuthService.js';


// Protected route component
const DiscordProtectedRoute = ({ children }) => {
  const [auth, setAuth] = React.useState(null);
  React.useEffect(() => {
    isAuthenticated().then((x) => setAuth(x));
  }, []);
  if (auth === null) return null; // loading
  return auth ? children : <Navigate to="/login" />;
};

function App() {
  return (
    <Router>
      <div className="app-container">
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/callback" element={
            <DiscordProtectedRoute>
              <Callback/>
            </DiscordProtectedRoute>
          }/>
          <Route path="/" element={
            <ProtectedRoute>
              <Layout>
                <Home />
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

