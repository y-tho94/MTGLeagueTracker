import { useState, useEffect } from 'react';

export const useAuth = () => {
  const [user, setUser] = useState(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Check if user is logged in
    const token = localStorage.getItem('userToken');
    if (token) {
      // In a real app, we would validate the token with the backend
      // and fetch user data
      setUser({
        id: 'mock-user-id',
        username: 'Mock User',
        discordId: '1234567890',
        email: 'user@example.com'
      });
    }
    setIsLoading(false);
  }, []);

  const login = (userData) => {
    localStorage.setItem('userToken', userData.token);
    setUser(userData);
  };

  const logout = () => {
    localStorage.removeItem('userToken');
    setUser(null);
  };

  return { user, isLoading, login, logout };
};