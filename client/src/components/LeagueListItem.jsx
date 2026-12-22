import React from 'react';
import PropTypes from 'prop-types';
import { useJWTContext } from '../context/JWTContext';

export default function LeagueListItem({ league, onDelete }) {
  const { token } = useJWTContext();
  const { id, name, description } = league;

  const isMember = league.members && league.members.includes(token?.user_id || '');

  const handleJoin = async () => {
    try {
      await import('../services/api').then(m => m.joinLeague(id, token.user_id));
      window.location.reload();
    } catch (e) {
      console.error(e);
      alert('Failed to join league.');
    }
  };

  return (
    <article className="league-item" aria-labelledby={`league-${id}-name`}>
      <header>
        <h2 id={`league-${id}-name`}>{name}</h2>
      </header>

      <p>{description || 'No description provided.'}</p>

      {isMember && (
        <span className="member-badge">Member</span>
      )}

      <nav className="league-actions">
        <a href={`/leagues/${id}`} aria-label={`View ${name}`}>View</a>
        {' | '}
        <a href={`/leagues/edit/${id}`} aria-label={`Edit ${name}`}>Edit</a>
        {!isMember && (
          <>{' | '}
            <button type="button" onClick={handleJoin} className="join-btn" aria-label={`Join ${name}`}>Join</button>
          </{isMember ? '' : '}}
        )}
        {onDelete && isMember && (
          <>{' | '}
            <button type="button" onClick={() => onDelete(id)} aria-label={`Delete ${name}`}>Delete</button>
          </{isMember ? '' : '}}
        )}
      </nav>
    </article>
  );
}

LeagueListItem.propTypes = {
  league: PropTypes.shape({
    id: PropTypes.string.isRequired,
    name: PropTypes.string.isRequired,
    description: PropTypes.string,
  }).isRequired,
  onDelete: PropTypes.func,
};
