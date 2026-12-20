// Service to fetch current user data from backend
import { getAuthToken } from './authService';

export const fetchCurrentUser = async () => {
  const token = await getAuthToken(); // retrieves stored token (cookie/localStorage)
  const res = await fetch('/api/me', {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });
  if (!res.ok) throw new Error('Failed to load user');
  return res.json();
};
