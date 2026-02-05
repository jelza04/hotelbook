import React, { useState, useEffect } from 'react';
import { Plus, Clock, CheckCircle, MapPin, Calendar, Users, Wifi, WifiOff, Loader2, DollarSign, Globe } from 'lucide-react';
import api from '../services/api';
import CreateRequestModal from '../components/CreateRequestModal';

const Dashboard = () => {
    const [backendStatus, setBackendStatus] = useState('checking');
    const [travelRequests, setTravelRequests] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [isModalOpen, setIsModalOpen] = useState(false);

    const fetchRequests = async () => {
        try {
            setLoading(true);
            const data = await api.getTravelRequests();
            setTravelRequests(data);
            setError(null);
        } catch (err) {
            console.warn('Using mock data because:', err.message);
            // Fallback to mock data for demonstration
            setTravelRequests([
                { id: 1, destination: 'London, UK', start_date: '2026-02-12', status: 'approved', travel_type: 'international', estimated_cost: 2500, purpose: 'Research Conf', funding_source: 'Grant A' },
                { id: 2, destination: 'New York, USA', start_date: '2026-03-05', status: 'pending', travel_type: 'domestic', estimated_cost: 1200, purpose: 'AI Summit', funding_source: 'Dept Fund' },
                { id: 3, destination: 'Tokyo, Japan', start_date: '2026-04-20', status: 'draft', travel_type: 'international', estimated_cost: 3000, purpose: 'Tech Symposium', funding_source: 'Grant B' },
            ]);
            if (err.message === 'Unauthorized') {
                setError('Backend is online, but you need to login to see real data.');
            }
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        const initDashboard = async () => {
            // 1. Check Health
            const health = await api.checkHealth();
            setBackendStatus(health ? 'online' : 'offline');

            // 2. Fetch Data
            await fetchRequests();
        };

        initDashboard();
    }, []);

    const handleCreateRequest = async (data) => {
        try {
            await api.createTravelRequest(data);
            setIsModalOpen(false);
            fetchRequests(); // Refresh list
        } catch (err) {
            alert('Failed to create request: ' + err.message);
        }
    };

    const getStatusStyle = (status) => {
        const s = status.toLowerCase();
        if (s === 'approved') return { bg: '#DCFCE7', text: '#166534' };
        if (s === 'pending') return { bg: '#FEF3C7', text: '#92400E' };
        if (s === 'rejected') return { bg: '#FEE2E2', text: '#991B1B' };
        return { bg: '#F1F5F9', text: '#475569' };
    };

    return (
        <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
                <div>
                    <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '0.5rem' }}>
                        <h1 style={{ fontSize: '2rem' }}>Travel Dashboard</h1>
                        <div style={{
                            display: 'flex',
                            alignItems: 'center',
                            gap: '6px',
                            padding: '4px 10px',
                            borderRadius: '20px',
                            fontSize: '0.75rem',
                            fontWeight: 600,
                            backgroundColor: backendStatus === 'online' ? '#DCFCE7' : backendStatus === 'offline' ? '#FEE2E2' : '#F1F5F9',
                            color: backendStatus === 'online' ? '#166534' : backendStatus === 'offline' ? '#991B1B' : '#475569'
                        }}>
                            {backendStatus === 'online' ? <Wifi size={12} /> : backendStatus === 'offline' ? <WifiOff size={12} /> : <Loader2 size={12} className="animate-spin" />}
                            API {backendStatus.toUpperCase()}
                        </div>
                    </div>
                    <p style={{ color: 'var(--text-muted)' }}>Manage your university travel requests and bookings.</p>
                </div>
                <button className="btn-primary" onClick={() => setIsModalOpen(true)}>
                    <Plus size={20} /> New Request
                </button>
            </div>

            <CreateRequestModal
                isOpen={isModalOpen}
                onClose={() => setIsModalOpen(false)}
                onSubmit={handleCreateRequest}
            />

            {error && (
                <div style={{
                    padding: '12px 20px',
                    backgroundColor: '#EFF6FF',
                    borderLeft: '4px solid var(--accent)',
                    borderRadius: '8px',
                    marginBottom: '2rem',
                    fontSize: '0.9rem',
                    color: '#1E40AF'
                }}>
                    {error}
                </div>
            )}

            <div style={{
                display: 'grid',
                gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))',
                gap: '1.5rem',
                marginBottom: '3rem'
            }}>
                <div className="card">
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '1rem' }}>
                        <div style={{ padding: '10px', backgroundColor: 'var(--secondary)', borderRadius: '10px' }}>
                            <Clock color="var(--primary)" size={24} />
                        </div>
                    </div>
                    <h3 style={{ color: 'var(--text-muted)', fontSize: '0.875rem', fontWeight: 500 }}>Pending Approvals</h3>
                    <p style={{ fontSize: '1.875rem', fontWeight: 700, margin: '0.5rem 0' }}>
                        {travelRequests.filter(r => r.status.toLowerCase() === 'pending').length.toString().padStart(2, '0')}
                    </p>
                    <div style={{ color: '#64748B', fontSize: '0.875rem' }}>Active requests in queue</div>
                </div>

                <div className="card">
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '1rem' }}>
                        <div style={{ padding: '10px', backgroundColor: '#DCFCE7', borderRadius: '10px' }}>
                            <CheckCircle color="#166534" size={24} />
                        </div>
                    </div>
                    <h3 style={{ color: 'var(--text-muted)', fontSize: '0.875rem', fontWeight: 500 }}>Approved Bookings</h3>
                    <p style={{ fontSize: '1.875rem', fontWeight: 700, margin: '0.5rem 0' }}>
                        {travelRequests.filter(r => r.status.toLowerCase() === 'approved').length.toString().padStart(2, '0')}
                    </p>
                    <div style={{ color: '#166534', fontSize: '0.875rem' }}>Ready for travel</div>
                </div>
            </div>

            <h2 style={{ marginBottom: '1.5rem' }}>Recent Requests</h2>
            <div className="card" style={{ padding: 0, overflow: 'hidden' }}>
                <div style={{ overflowX: 'auto' }}>
                    <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
                        <thead style={{ backgroundColor: '#F8FAFC', borderBottom: '1px solid var(--border)' }}>
                            <tr>
                                {['Destination / Purpose', 'Type', 'Start Date', 'Cost', 'Status', 'Actions'].map((header) => (
                                    <th key={header} style={{ padding: '16px 24px', fontWeight: 600, color: 'var(--text-muted)', fontSize: '0.875rem' }}>{header}</th>
                                ))}
                            </tr>
                        </thead>
                        <tbody>
                            {loading ? (
                                <tr>
                                    <td colSpan="6" style={{ textAlign: 'center', padding: '40px', color: 'var(--text-muted)' }}>
                                        <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '10px' }}>
                                            <Loader2 size={24} className="animate-spin" /> Loading requests...
                                        </div>
                                    </td>
                                </tr>
                            ) : travelRequests.length === 0 ? (
                                <tr>
                                    <td colSpan="6" style={{ textAlign: 'center', padding: '40px', color: 'var(--text-muted)' }}>No travel requests found.</td>
                                </tr>
                            ) : travelRequests.map((row, i) => {
                                const style = getStatusStyle(row.status);
                                return (
                                    <tr key={i} style={{ borderBottom: '1px solid var(--border)' }}>
                                        <td style={{ padding: '16px 24px' }}>
                                            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                                                <MapPin size={16} color="var(--primary)" />
                                                <div>
                                                    <div style={{ fontWeight: 600 }}>{row.destination}</div>
                                                    <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{row.purpose} / {row.funding_source || 'Dept Fund'}</div>
                                                </div>
                                            </div>
                                        </td>
                                        <td style={{ padding: '16px 24px' }}>
                                            <div style={{ display: 'flex', alignItems: 'center', gap: '6px', fontSize: '0.875rem', color: 'var(--text-muted)' }}>
                                                <Globe size={14} /> {row.travel_type.charAt(0).toUpperCase() + row.travel_type.slice(1)}
                                            </div>
                                        </td>
                                        <td style={{ padding: '16px 24px' }}>
                                            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '0.875rem', color: 'var(--text-muted)' }}>
                                                <Calendar size={14} /> {new Date(row.start_date).toLocaleDateString()}
                                            </div>
                                        </td>
                                        <td style={{ padding: '16px 24px' }}>
                                            <div style={{ fontWeight: 600, color: 'var(--text)' }}>
                                                ${row.estimated_cost?.toLocaleString()}
                                            </div>
                                        </td>
                                        <td style={{ padding: '16px 24px' }}>
                                            <span style={{
                                                padding: '4px 12px',
                                                borderRadius: '20px',
                                                fontSize: '0.75rem',
                                                fontWeight: 600,
                                                backgroundColor: style.bg,
                                                color: style.text
                                            }}>
                                                {row.status.toUpperCase()}
                                            </span>
                                        </td>
                                        <td style={{ padding: '16px 24px' }}>
                                            <button style={{ color: 'var(--primary)', background: 'none', border: 'none', fontWeight: 600, fontSize: '0.875rem' }}>Details</button>
                                        </td>
                                    </tr>
                                );
                            })}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
