import React from 'react';
import { useUser } from '../hooks/useUser';

const Home = () => {
  const {user, loading} = useUser();

  return (
    <div className="p-4">
      {loading ? <p>Loading…</p> : <h1 className="text-2xl font-bold">Welcome, {user?.display_name || 'User'}!</h1>}
    </div>
  );
};

export default Home;
