import axios from 'axios';

const API_BASE = `${import.meta.env.VITE_API_URL}/auth`;

// Server token endpoint – returns token stored in the session
export const getServerToken = async () => {
  try {
    const res = await fetch(`${API_BASE}/token`, { credentials: 'include' });
    if (!res.ok) return null;
    const data = await res.json();
    return data.token || null;
  } catch (e) {
    console.error('Server token fetch failed:', e);
    return null;
  }
};

// Simple authentication check using server session
export const isAuthenticated = async () => {
  const token = await getServerToken();
  return !!token;
};

// Logout – clear session on the backend and redirect to home
export const logout = async () => {
  try {
    const res = await axios.post(`${API_BASE}/logout`, {}, { withCredentials: true });
    if (res.status >= 400) throw new Error(res.data?.message || 'Logout failed');
    window.location.href = '/';
  } catch (e) {
    console.error('Logout error:', e);
  }
};

// Helper to read token from localStorage (used by userService)
export const getAuthToken = async () => {
  return localStorage.getItem('auth_token');
};