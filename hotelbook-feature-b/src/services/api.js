const API_BASE_URL = ''; // Relative path because of Vite proxy

export const api = {
    /**
     * Check if the backend is reachable
     */
    checkHealth: async () => {
        try {
            const response = await fetch(`${API_BASE_URL}/api/health`);
            if (!response.ok) throw new Error('Health check failed');
            return await response.json();
        } catch (error) {
            console.error('Backend health check error:', error);
            return null;
        }
    },

    /**
     * Register a new user
     */
    register: async (userData) => {
        try {
            const response = await fetch(`${API_BASE_URL}/api/auth/register`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(userData)
            });
            if (!response.ok) {
                let errorMsg = 'Registration failed';
                try {
                    const errorData = await response.json();
                    errorMsg = errorData.detail || errorMsg;
                } catch (e) {
                    errorMsg = await response.text();
                }
                throw new Error(errorMsg);
            }
            return await response.json();
        } catch (error) {
            console.error('Registration API Error:', error);
            throw error;
        }
    },

    /**
     * Login user (FastAPI OAuth2 compatible)
     */
    login: async (username, password) => {
        try {
            // FastAPI OAuth2PasswordRequestForm expects form-data
            const formData = new URLSearchParams();
            formData.append('username', username);
            formData.append('password', password);

            const response = await fetch(`${API_BASE_URL}/api/auth/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
                body: formData
            });

            if (!response.ok) {
                let errorMsg = 'Login failed';
                try {
                    const errorData = await response.json();
                    errorMsg = errorData.detail || errorMsg;
                } catch (e) {
                    errorMsg = await response.text();
                }
                throw new Error(errorMsg);
            }

            const data = await response.json();
            if (data.access_token) {
                localStorage.setItem('token', data.access_token);
            }
            return data;
        } catch (error) {
            console.error('Login API Error:', error);
            throw error;
        }
    },

    /**
     * Get current user profile
     */
    getMe: async () => {
        try {
            const token = localStorage.getItem('token');
            if (!token) return null;

            const response = await fetch(`${API_BASE_URL}/api/auth/me`, {
                headers: { 'Authorization': `Bearer ${token}` }
            });

            if (!response.ok) {
                localStorage.removeItem('token');
                return null;
            }
            return await response.json();
        } catch (error) {
            return null;
        }
    },

    /**
     * Fetch all travel requests
     */
    getTravelRequests: async () => {
        try {
            const token = localStorage.getItem('token');
            const headers = {
                'Content-Type': 'application/json',
            };
            if (token) headers['Authorization'] = `Bearer ${token}`;

            const response = await fetch(`${API_BASE_URL}/api/travel-requests/`, { headers });

            if (response.status === 401) throw new Error('Unauthorized');
            if (!response.ok) throw new Error('Failed to fetch travel requests');

            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    },

    /**
     * Create a new travel request
     */
    createTravelRequest: async (data) => {
        try {
            const token = localStorage.getItem('token');
            const headers = {
                'Content-Type': 'application/json',
            };
            if (token) headers['Authorization'] = `Bearer ${token}`;

            const response = await fetch(`${API_BASE_URL}/api/travel-requests/`, {
                method: 'POST',
                headers,
                body: JSON.stringify(data)
            });

            if (!response.ok) throw new Error('Failed to create travel request');
            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    },

    /**
     * Approve or Reject a travel request
     */
    approveRequest: async (requestId, status, comments) => {
        try {
            const token = localStorage.getItem('token');
            const headers = {
                'Content-Type': 'application/json',
            };
            if (token) headers['Authorization'] = `Bearer ${token}`;

            const response = await fetch(`${API_BASE_URL}/api/approvals/`, {
                method: 'POST',
                headers,
                body: JSON.stringify({
                    travel_request_id: requestId,
                    status,
                    comments,
                    approval_level: 1
                })
            });

            if (!response.ok) throw new Error('Failed to update approval');
            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    }
};

export default api;
