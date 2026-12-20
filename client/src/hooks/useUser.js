import { useState, useEffect } from 'react';
import { fetchCurrentUser } from '../services/userService';

export const useUser = () => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;
    fetchCurrentUser()
      .then(u => { if (!cancelled) setUser(u); })
      .catch(e => console.warn('user load error', e))
      .finally(() => !cancelled && setLoading(false));
  }, []);

  return { user, loading };
};