import React from 'react';
import { LayoutDashboard, Plane, History, User, LogOut } from 'lucide-react';

const Header = ({ user, onLogout }) => {
    return (
        <nav style={{
            backgroundColor: 'var(--primary)',
            color: 'white',
            padding: '1rem 2rem',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            position: 'sticky',
            top: 0,
            zIndex: 100,
            boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)'
        }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <div style={{ backgroundColor: 'white', padding: '8px', borderRadius: '8px' }}>
                    <Plane color="var(--primary)" size={24} />
                </div>
                <h2 style={{ color: 'white', margin: 0, fontSize: '1.5rem' }}>UTHBMS</h2>
            </div>

            <div style={{ display: 'flex', gap: '2rem', alignItems: 'center' }}>
                <a href="#" style={{ color: 'white', display: 'flex', alignItems: 'center', gap: '6px', textDecoration: 'none', fontWeight: 500 }}>
                    <LayoutDashboard size={18} /> Dashboard
                </a>
                <a href="#" style={{ color: 'rgba(255,255,255,0.8)', display: 'flex', alignItems: 'center', gap: '6px', textDecoration: 'none' }}>
                    <Plane size={18} /> My Travels
                </a>
                <a href="#" style={{ color: 'rgba(255,255,255,0.8)', display: 'flex', alignItems: 'center', gap: '6px', textDecoration: 'none' }}>
                    <History size={18} /> History
                </a>
            </div>

            <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <div style={{ textAlign: 'right', display: 'block' }}>
                    <div style={{ fontWeight: 600 }}>{user?.full_name || 'User'}</div>
                    <div style={{ fontSize: '0.75rem', color: 'rgba(255,255,255,0.7)', textTransform: 'capitalize' }}>
                        {user?.role || 'Member'}
                    </div>
                </div>

                <button
                    onClick={onLogout}
                    title="Logout"
                    style={{
                        width: '40px',
                        height: '40px',
                        borderRadius: '50%',
                        backgroundColor: 'rgba(255,100,100,0.2)',
                        border: '1px solid rgba(255,255,255,0.2)',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        cursor: 'pointer',
                        color: 'white',
                        transition: 'all 0.2s'
                    }}
                    onMouseOver={(e) => e.currentTarget.style.backgroundColor = 'rgba(255,100,100,0.4)'}
                    onMouseOut={(e) => e.currentTarget.style.backgroundColor = 'rgba(255,100,100,0.2)'}
                >
                    <LogOut size={18} />
                </button>
            </div>
        </nav>
    );
};

export default Header;
