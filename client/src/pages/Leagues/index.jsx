import React, { useEffect, useState } from 'react';
import { getLeagues, deleteLeague as apiDeleteLeague } from '../../services/api';
import LeagueListItem from '../../components/LeagueListItem';

export default function LeagueList() {
  const [leagues, setLeagues] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  async function fetchData() {
    try {
      const data = await getLeagues();
      setLeagues(data);
    } catch (e) {
      console.error(e);
      setError('Could not load leagues.');
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchData();
  }, []);

  async function deleteLeague(id) {
    if (!window.confirm('Delete this league?')) return;
    try {
      await apiDeleteLeague(id);
      setLeagues(leagues.filter((l) => l.id !== id));
    } catch (e) {
      console.error(e);
      alert('Failed to delete.');
    }
  }

  if (loading) return <p>Loading leagues…</p>;
  if (error) return <p>{error}</p>;

  return (
    <section className="leagues-page">
      <header>
        <h1>Leagues</h1>
        <a href="/leagues/create" className="btn-primary">
          New League
        </a>
      </header>

      {leagues.length === 0 ? (
        <p>No leagues yet.</p>
      ) : (
        <div className="league-list">
          {leagues.map((l) => (
            <LeagueListItem key={l.id} league={l} onDelete={deleteLeague}
            />
          ))}
        </div>
      )}
    </section>
  );
}
