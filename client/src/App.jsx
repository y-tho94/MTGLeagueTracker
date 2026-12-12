import { BrowserRouter as Router } from 'react-router-dom';
import Layout from './components/Layout/Layout';
import './App.css';

function App() {
  return (
    <Router>
      <Layout>
        <div className="app-content">
          <h1>Welcome to League Tracker</h1>
          <p>Your application content goes here.</p>
        </div>
      </Layout>
    </Router>
  );
}

export default App
