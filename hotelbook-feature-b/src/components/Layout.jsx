import React from 'react';
import Header from './Header';

const Layout = ({ children, user, onLogout }) => {
    return (
        <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
            <Header user={user} onLogout={onLogout} />
            <main style={{ flex: 1, padding: '2rem', maxWidth: '1200px', margin: '0 auto', width: '100%' }}>
                {children}
            </main>
            <footer style={{
                padding: '2rem',
                textAlign: 'center',
                borderTop: '1px solid var(--border)',
                color: 'var(--text-muted)',
                backgroundColor: 'white'
            }}>
                © 2026 UTHBMS - University Travel and Hotel Booking Management System
            </footer>
        </div>
    );
};

export default Layout;
