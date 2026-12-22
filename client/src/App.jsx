import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import Callback from './pages/Callback.jsx';
import Home from './pages/Home.jsx';
import Login from './pages/Login';
import './App.css';
import LeagueList from './pages/Leagues/index';
import LeagueForm from './pages/Leagues/Form';
import LeagueDetail from './pages/Leagues/Detail';
import { useAuth } from './hooks/useAuth.js';


// Protected route component
const ProtectedRoute = ({ children }) => {
  let auth = useAuth();
  console.log(auth);
  if (auth === null) return null; // loading
  return auth !== null ? children : <Navigate to="/login" />;
};

function App() {
  return (
    <Router>
      <div className="app-container">
        <Layout>
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route path="/callback" element={<Callback />} />
            <Route path="/" element={
              <ProtectedRoute>
                  <Home />
              </ProtectedRoute>
            } />
            <Route path="/settings" element={
              <ProtectedRoute>
                
                  <div className="app-content">
                    <h1>Settings Page</h1>
                  </div>
              </ProtectedRoute>
            } />

            <Route path="/leagues" element={<ProtectedRoute><LeagueList /></ProtectedRoute>} />
            <Route path="/leagues/create" element={<ProtectedRoute><LeagueForm /></ProtectedRoute>} />
            <Route path="/leagues/edit/:id" element={<ProtectedRoute><LeagueForm isEdit={true} /></ProtectedRoute>} />
            <Route path="/leagues/:id" element={<ProtectedRoute><LeagueDetail /></ProtectedRoute>} />
          </Routes>
          </Layout>
      </div>
    </Router>
  );
}

export default App;

