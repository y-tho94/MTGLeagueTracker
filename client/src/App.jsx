import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import Callback from './pages/Callback.jsx';
import Home from './pages/Home.jsx';
import Login from './pages/Login';
import './App.css';
import { useAuth } from './hooks/useAuth.js';


// Protected route component
const ProtectedRoute = ({ children }) => {
  let auth = useAuth();
  if (auth === null) return null; // loading
  return auth ? children : <Navigate to="/login" />;
};

function App() {
  return (
    <Router>
      <div className="app-container">
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/callback" element={<Callback/>}/>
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

