import React, { useState, useEffect } from 'react';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import Login from './pages/Login';
import Register from './pages/Register';
import api from './services/api';

function App() {
  const [user, setUser] = useState(null);
  const [currentPage, setCurrentPage] = useState('login'); // 'login', 'register', 'dashboard'
  const [isInitializing, setIsInitializing] = useState(true);

  useEffect(() => {
    const checkAuth = async () => {
      const userData = await api.getMe();
      if (userData) {
        setUser(userData);
        setCurrentPage('dashboard');
      }
      setIsInitializing(false);
    };
    checkAuth();
  }, []);

  const handleLoginSuccess = async () => {
    const userData = await api.getMe();
    setUser(userData);
    setCurrentPage('dashboard');
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    setUser(null);
    setCurrentPage('login');
  };

  if (isInitializing) {
    return (
      <div style={{ display: 'flex', height: '100vh', alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: '20px' }}>
        <div style={{ width: '40px', height: '40px', border: '4px solid #f3f3f3', borderTop: '4px solid var(--primary)', borderRadius: '50%', animation: 'spin 1s linear infinite' }} />
        <p style={{ color: 'var(--text-muted)' }}>Initializing Portal...</p>
        <style>{`@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }`}</style>
      </div>
    );
  }

  return (
    <>
      {currentPage === 'login' && <Login onSwitchToRegister={() => setCurrentPage('register')} onLoginSuccess={handleLoginSuccess} />}
      {currentPage === 'register' && <Register onSwitchToLogin={() => setCurrentPage('login')} onRegisterSuccess={() => setCurrentPage('login')} />}

      {currentPage === 'dashboard' && (
        <Layout user={user} onLogout={handleLogout}>
          <Dashboard user={user} />
        </Layout>
      )}
    </>
  );
}

export default App;
