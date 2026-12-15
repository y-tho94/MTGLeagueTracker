import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { authService } from '../../services/authService';
import './Login.css';

const Login = () => {
  const navigate = useNavigate();
  const [isLoading, setIsLoading] = useState(false);

  const handleDiscordLogin = async () => {
    setIsLoading(true);
    try {
      console.log('Initiating Discord login...');
      
      // In a real implementation, this would redirect to Discord OAuth
      // For now, we'll simulate the login process
      const response = await authService.discordLogin();
      
      // Store token in localStorage
      localStorage.setItem('userToken', response.token);
      
      // Navigate to home after successful login
      navigate('/');
    } catch (error) {
      console.error('Login failed:', error);
      setIsLoading(false);
    }
  };

  const handleGuestLogin = async () => {
    setIsLoading(true);
    try {
      console.log('Logging in as guest...');
      
      const response = await authService.guestLogin();
      
      // Store token in localStorage
      localStorage.setItem('userToken', response.token);
      
      // Navigate to home after successful login
      navigate('/');
    } catch (error) {
      console.error('Guest login failed:', error);
      setIsLoading(false);
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <h1>MTG League Tracker</h1>
        <p>Welcome back! Please sign in with your Discord account.</p>
        <button 
          className="discord-login-btn"
          onClick={handleDiscordLogin}
          disabled={isLoading}
        >
          <span className="discord-icon">🌐</span>
          {isLoading ? 'Logging in...' : 'Login with Discord'}
        </button>
        <div className="login-options">
          <p>or</p>
          <button 
            className="guest-login-btn"
            onClick={handleGuestLogin}
            disabled={isLoading}
          >
            {isLoading ? 'Loading...' : 'Continue as Guest'}
          </button>
        </div>
        <div className="login-info">
          <p>By logging in, you agree to our Terms of Service and Privacy Policy.</p>
        </div>
      </div>
    </div>
  );
};

export default Login;