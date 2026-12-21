import { useContext } from 'react';
import { JWTContext } from '../context/JWTContext';

export const useAuth = () => {
  const context = useContext(JWTContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }

  const token = context.token
  return token;
};