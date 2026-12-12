import React from 'react';
import './Sidebar.css';

const Sidebar = ({ isOpen, onClose }) => {
  return (
    <>
      {isOpen && (
        <div 
          className="sidebar-overlay" 
          onClick={onClose}
          aria-hidden="true"
        />
      )}
      
      <aside 
        className={`sidebar ${isOpen ? 'sidebar-open' : 'sidebar-closed'}`}
        role="complementary"
        aria-label="Main navigation"
        aria-hidden={!isOpen}
      >
        <nav className="sidebar-nav" role="navigation">
          <ul className="sidebar-nav-list">
            <li className="sidebar-nav-item">
              <a href="/" className="sidebar-nav-link" onClick={onClose}>
                Home
              </a>
            </li>
            <li className="sidebar-nav-item">
              <a href="/leagues" className="sidebar-nav-link" onClick={onClose}>
                Leagues
              </a>
            </li>
            <li className="sidebar-nav-item">
              <a href="/players" className="sidebar-nav-link" onClick={onClose}>
                Players
              </a>
            </li>
            <li className="sidebar-nav-item">
              <a href="/matches" className="sidebar-nav-link" onClick={onClose}>
                Matches
              </a>
            </li>
            <li className="sidebar-nav-item">
              <a href="/settings" className="sidebar-nav-link" onClick={onClose}>
                Settings
              </a>
            </li>
          </ul>
        </nav>
      </aside>
    </>
  );
};

export default Sidebar;