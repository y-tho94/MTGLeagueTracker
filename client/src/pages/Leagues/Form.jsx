import React, { useEffect, useState } from 'react';
import { createLeague, getLeague, updateLeague } from '../../services/api';

export default function LeagueForm({ isEdit = false }) {
  const [form, setForm] = useState({
    name: '',
    description: '',
    start_date: '',
    end_date: ''
  });
  const [loading, setLoading] = useState(isEdit);
  const [error, setError] = useState(null);

  const leagueId = isEdit ? window.location.pathname.split('/').pop() : null;

  useEffect(() => {
    if (!isEdit) return;
    async function fetch() {
      try {
        const data = await getLeague(leagueId);
        setForm({
          name: data.name,
          description: data.description || '',
          start_date: new Date(data.start_date).toISOString().slice(0, 16),
          end_date: new Date(data.end_date).toISOString().slice(0, 16)
        });
      } catch (e) {
        console.error(e);
        setError('Could not load league.');
      } finally {
        setLoading(false);
      }
    }
    fetch();
  }, [isEdit, leagueId]);

  async function handleSubmit(e) {
    e.preventDefault();
    try {
      const payload = {
        ...form,
        start_date: new Date(form.start_date).toISOString(),
        end_date: new Date(form.end_date).toISOString()
      };
      if (isEdit) await updateLeague(leagueId, payload);
      else await createLeague(payload);
      window.location.href = '/leagues';
    } catch (e) {
      console.error(e);
      setError('Failed to save league.');
    }
  }

  const actionText = isEdit ? 'Update League' : 'Create League';

  if (loading) return <p>Loading…</p>;
  if (error) return <p>{error}</p>;

  return (
    <section className="league-form-page">
      <header>
        <h1>{actionText}</h1>
      </header>

      <form onSubmit={handleSubmit} aria-label={actionText}>
        <label htmlFor="name">League Name</label>
        <input
          id="name"
          type="text"
          required
          value={form.name}
          onChange={(e) => setForm({ ...form, name: e.target.value })}
        />

        <label htmlFor="description">Description</label>
        <textarea
          id="description"
          rows="4"
          value={form.description}
          onChange={(e) => setForm({ ...form, description: e.target.value })}
        />

        <label htmlFor="start_date">Start Date & Time</label>
        <input
          id="start_date"
          type="datetime-local"
          required
          value={form.start_date}
          onChange={(e) => setForm({ ...form, start_date: e.target.value })}
        />

        <label htmlFor="end_date">End Date & Time</label>
        <input
          id="end_date"
          type="datetime-local"
          required
          value={form.end_date}
          onChange={(e) => setForm({ ...form, end_date: e.target.value })}
        />

        <button type="submit" className="btn-primary">
          {actionText}
        </button>
      </form>
    </section>
  );
}
