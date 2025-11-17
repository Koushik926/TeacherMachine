import React, { useState } from 'react';
import API from '../api/apiClient';

export default function Login() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [email, setEmail] = useState('');
  const [mode, setMode] = useState('login'); // 'login' or 'register'
  const [role, setRole] = useState('student');
  const [message, setMessage] = useState('');

  const login = async (e) => {
    e.preventDefault();
    try {
      const form = new URLSearchParams();
      form.append('username', username);
      form.append('password', password);
      const res = await API.post('/token', form);
      localStorage.setItem('tm_token', res.data.access_token);
      setMessage('Logged in');
    } catch (err) {
      setMessage(err.response?.data?.detail || 'Login failed');
    }
  };

  const register = async (e) => {
    e.preventDefault();
    try {
      await API.post('/register', { username, email, password, role });
      setMessage('Registered. Please login.');
      setMode('login');
    } catch (err) {
      setMessage(err.response?.data?.detail || 'Registration failed');
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>{mode === 'login' ? 'Login' : 'Register'}</h2>
      <form onSubmit={mode === 'login' ? login : register}>
        <div>
          <label>Username</label>
          <br />
          <input value={username} onChange={(e) => setUsername(e.target.value)} />
        </div>
        {mode === 'register' && (
          <div>
            <label>Email</label>
            <br />
            <input value={email} onChange={(e) => setEmail(e.target.value)} />
          </div>
        )}
        {mode === 'register' && (
          <div>
            <label>Role</label>
            <br />
            <select value={role} onChange={(e) => setRole(e.target.value)}>
              <option value="student">Student</option>
              <option value="teacher">Teacher</option>
              <option value="parent">Parent</option>
            </select>
          </div>
        )}
        <div>
          <label>Password</label>
          <br />
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
        </div>
        <div style={{ marginTop: 10 }}>
          <button type="submit">{mode === 'login' ? 'Login' : 'Register'}</button>
          <button type="button" onClick={() => setMode(mode === 'login' ? 'register' : 'login')} style={{ marginLeft: 10 }}>
            {mode === 'login' ? 'Switch to Register' : 'Switch to Login'}
          </button>
        </div>
      </form>
      {message && <p>{message}</p>}
    </div>
  );
}
