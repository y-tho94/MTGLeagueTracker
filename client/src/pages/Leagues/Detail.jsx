import React, { useEffect, useState } from 'react';
import { getLeague } from '../../services/api';

export default function LeagueDetail() {
  const leagueId = window.location.pathname.split('/').pop();
  const [league, setLeague] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetch() {
      try {
        const data = await getLeague(leagueId);
        setLeague(data);
      } catch (e) {
        console.error(e);
        setError('Could not load league.');
      } finally {
        setLoading(false);
      }
    }
    fetch();
  }, [leagueId]);

  if (loading) return <p>Loading…</p>;
  if (error) return <p>{error}</p>;

  const { name, description, start_date, end_date, players = [] } = league || {};

  return (
    <section className="league-detail-page">
      <header>
        <h1>{name}</h1>
        <a href={`/leagues/edit/${leagueId}`} className="btn-secondary">
          Edit
        </a>
      </header>

      <p><strong>Description:</strong> {description || 'None'}</p>
      <p><strong>Start:</strong> {new Date(start_date).toLocaleString()}</p>
      <p><strong>End:</strong> {new Date(end_date).toLocaleString()}</p>

      <section aria-labelledby="players-heading">
        <h2 id="players-heading">Players</h2>
        {players.length === 0 ? (
          <p>No players yet.</p>
        ) : (
          <ul className="player-list">
            {players.map((p) => (
              <li key={p.id}>
                {p.user.username} – Wins: {p.wins}, Losses: {p.losses}
              </li>
            ))}
          </ul>
        )}
      </section>
    </section>
  );
}
