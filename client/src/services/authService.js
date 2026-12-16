import axios from 'axios';

const API_BASE = 'http://localhost:5000/api';

export async function refreshAccessToken(refreshToken) {
  try {
    const res = await axios.post(`${API_BASE}/auth/refresh`, { refresh_token: refreshToken }, { withCredentials: true });
    return res.data;
  } catch (e) {
    console.error('Refresh failed', e);
    throw e;
  }
}

// Save tokens to localStorage
export function saveTokens(token, expiry, refreshToken) {
  const tokenObj = { token, expiry };
  const refreshObj = { refresh_token: refreshToken };
  localStorage.setItem('userToken', JSON.stringify(tokenObj));
  localStorage.setItem('refreshToken', JSON.stringify(refreshObj));
}

// Simple authentication check
export const getToken = async () => {
  // Check local storage for token and expiry
  const cached = localStorage.getItem('userToken');
  if (cached) {
    try {
      const parsed = JSON.parse(cached);
      const now = Date.now();
      if (parsed.expiry && now < parsed.expiry) {
        return parsed.token;
      }
      else {
        // Token expired, try to refresh
        const refreshCached = localStorage.getItem('refreshToken');
        if (refreshCached) {
          const refreshParsed = JSON.parse(refreshCached);
          try {
            const newTokens = await refreshAccessToken(refreshParsed.refresh_token);
            const newExpiry = Date.now() + (newTokens.expires_in * 1000);
            localStorage.setItem('userToken', JSON.stringify({ token: newTokens.token, expiry: newExpiry }));
            localStorage.setItem('refreshToken', JSON.stringify({ refresh_token: newTokens.refresh_token }));
            return newTokens.token;
          } catch (e) {
            console.error('Refresh failed:', e);
            return null;
          }
        }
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

export const isAuthenticated = async () => {
  const token = await getToken();
  return !!token;
};