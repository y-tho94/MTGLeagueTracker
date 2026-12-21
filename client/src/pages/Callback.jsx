import { useEffect, useContext } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import { JWTContext } from '../context/JWTContext.jsx';

export default function Callback() {
  const navigate = useNavigate();
  const location = useLocation();
  const { setToken } = useContext(JWTContext);

  useEffect(() => {
    const params = new URLSearchParams(location.search);
    const token = params.get('token');
    if (token) {
      // Store in context/localStorage via JWTProvider effect
      setToken(token);
      navigate('/');
    } else {
      navigate('/login');
    }
  }, [location, setToken, navigate]);

  return null;
}
