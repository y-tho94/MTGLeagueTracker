import React from 'react';
import './Footer.css';

const Footer = () => {
  return (
    <footer className="footer" role="contentinfo">
      <div className="footer-container">
        <p className="footer-text">
          &copy; {new Date().getFullYear()} MTG League Tracker. All rights reserved.
        </p>
        <nav className="footer-nav" role="navigation">
          <ul className="footer-nav-list">
            <li className="footer-nav-item">
              <a href="/about" className="footer-nav-link">About</a>
            </li>
            <li className="footer-nav-item">
              <a href="/privacy" className="footer-nav-link">Privacy</a>
            </li>
            <li className="footer-nav-item">
              <a href="/terms" className="footer-nav-link">Terms</a>
            </li>
          </ul>
        </nav>
      </div>
    </footer>
  );
};

export default Footer;