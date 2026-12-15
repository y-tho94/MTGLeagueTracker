import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import './Header.css';

const Header = ({ isMobile, onMenuToggle, isSidebarOpen }) => {
  const navigate = useNavigate();
  
  const handleLogout = () => {
    localStorage.removeItem('userToken');
    navigate('/login');
  };

  return (
    <header className="header" role="banner">
      <div className="header-container">
        {isMobile && (  
          <button 
            className="header-menu-button"
            onClick={onMenuToggle}
            aria-label={isSidebarOpen ? "Close menu" : "Open menu"}
            aria-expanded={isSidebarOpen}
            aria-controls="sidebar"
          >
            <span className="hamburger"></span>
            <span className="hamburger"></span>
            <span className="hamburger"></span>
          </button>
          )
        }
        
        {isMobile ? null : (         
          <>  
            <h1 className="header-title">MTG League Tracker</h1>
          
            <nav className="header-nav" role="navigation">
              <ul className="nav-list">
                <li className="nav-item"><Link to="/" className="nav-link">Home</Link></li>
                <li className="nav-item"><Link to="/leagues" className="nav-link">Leagues</Link></li>
                <li className="nav-item"><Link to="/players" className="nav-link">Players</Link></li>
                <li className="nav-item"><Link to="/matches" className="nav-link">Matches</Link></li>
                <li className="nav-item"><Link to="/settings" className="nav-link">Settings</Link></li>
                <li className="nav-item">
                  <button className="logout-btn" onClick={handleLogout}>
                    Logout
                  </button>
                </li>
              </ul>
            </nav>
          </>
        )}
      </div>
    </header>
  );
};

export default Header;