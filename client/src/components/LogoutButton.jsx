import { useContext } from 'react';
import { JWTContext } from '../context/JWTContext.jsx';
import { useNavigate } from 'react-router-dom';

export default function LogoutButton() {
  const navigate = useNavigate();
  const { setToken } = useContext(JWTContext);

  async function handleLogout() {
    try {
      await fetch('/api/auth/logout', { method: 'POST' });
      setToken(null); // clears localStorage via context effect
      navigate('/login');
    } catch (e) {
      console.error('Logout failed', e);
    }
  }

  return <button onClick={handleLogout}>Logout</button>;
}
