import React from 'react';
import './Header.css';

const Header = ({ isMobile, onMenuToggle, isSidebarOpen }) => {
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
                <li className="nav-item"><a href="/" className="nav-link">Home</a></li>
                <li className="nav-item"><a href="/leagues" className="nav-link">Leagues</a></li>
                <li className="nav-item"><a href="/players" className="nav-link">Players</a></li>
                <li className="nav-item"><a href="/matches" className="nav-link">Matches</a></li>
                <li className="nav-item"><a href="/settings" className="nav-link">Settings</a></li>
              </ul>
            </nav>
          </>
        )}
      </div>
    </header>
  );
};

export default Header;