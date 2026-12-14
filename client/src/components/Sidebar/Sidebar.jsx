import React from 'react';
import { Link } from 'react-router-dom';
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
              <Link to="/" className="sidebar-nav-link" onClick={onClose}>
                Home
              </Link>
            </li>
            <li className="sidebar-nav-item">
              <Link to="/leagues" className="sidebar-nav-link" onClick={onClose}>
                Leagues
              </Link>
            </li>
            <li className="sidebar-nav-item">
              <Link to="/players" className="sidebar-nav-link" onClick={onClose}>
                Players
              </Link>
            </li>
            <li className="sidebar-nav-item">
              <Link to="/matches" className="sidebar-nav-link" onClick={onClose}>
                Matches
              </Link>
            </li>
            <li className="sidebar-nav-item">
              <Link to="/settings" className="sidebar-nav-link" onClick={onClose}>
                Settings
              </Link>
            </li>
          </ul>
        </nav>
      </aside>
    </>
  );
};

export default Sidebar;