import { createContext, useState, useEffect } from 'react';

export const JWTContext = createContext({
  token: null,
  setToken: () => {},
  authorizedFetch: async () => {}
});

export function JWTProvider({ children }) {
  const [token, setToken] = useState(() => localStorage.getItem('jwt'));

  // Persist token to localStorage
  useEffect(() => {
    if (token) localStorage.setItem('jwt', token);
    else localStorage.removeItem('jwt');
  }, [token]);

  const authorizedFetch = async (url, init = {}) => {
    const headers = { ...init.headers, Authorization: `Bearer ${token}` };
    return fetch(url, { ...init, headers });
  };

  return (
    <JWTContext.Provider value={{ token, setToken, authorizedFetch }}>
      {children}
    </JWTContext.Provider>
  );
}
