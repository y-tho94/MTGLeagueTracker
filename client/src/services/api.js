// client/src/services/api.js

const API_BASE = import.meta.env.VITE_API_URL;

export async function getLeagues() {
  const res = await fetch(`${API_BASE}/leagues`);
  return res.json();
}

export async function getLeague(id) {
  const res = await fetch(`${API_BASE}/leagues/${id}`);
  return res.json();
}

export async function createLeague(data) {
  const res = await fetch(`${API_BASE}/leagues`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  return res.json();
}

export async function updateLeague(id, data) {
  const res = await fetch(`${API_BASE}/leagues/${id}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  return res.json();
}

export async function joinLeague(id, userId) {
  const res = await fetch(`${API_BASE}/leagues/join`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ league_id: id, password: '', user_id: userId }),
  });
  return res.json();
}

export async function deleteLeague(id, data) {
  const res = await fetch(`${API_BASE}/leagues/${id}`, {
    method: 'DELETE',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  return res.json();
}
