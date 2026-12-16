import axios from 'axios';

export default function Home() {

    // Start OAuth by navigating directly
    const handleLogin = () => {
      window.location.href = 'http://localhost:5000/api/auth/discord/login';
    };

    return (
        <div style={{ textAlign: 'center', marginTop: '4rem' }}>
            <h1>MTG League Tracker</h1>
            <p>Welcome! Use the button below to log in with Discord.</p>
            <button onClick={() => handleLogin()} style={{ padding: '1rem 2rem', fontSize: '1.2rem', cursor: 'pointer' }}>
                Log in with Discord
            </button>
        </div>
    );
}