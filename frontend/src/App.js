import React from 'react';
import { BrowserRouter, Routes, Route, Link, Navigate } from 'react-router-dom';
import './App.css';
import Login from './components/Login';
import StudentDashboard from './components/StudentDashboard';
import TeacherDashboard from './components/TeacherDashboard';
import ParentDashboard from './components/ParentDashboard';

function App() {
  return (
    <BrowserRouter>
      <div className="App">
        <header className="App-header">
          <h1>TeacherMachine</h1>
          <nav>
            <Link to="/login" style={{ marginRight: 10 }}>Login</Link>
            <Link to="/student" style={{ marginRight: 10 }}>Student</Link>
            <Link to="/teacher" style={{ marginRight: 10 }}>Teacher</Link>
            <Link to="/parent">Parent</Link>
          </nav>
        </header>

        <main>
          <Routes>
            <Route path="/" element={<Login />} />
            <Route path="/login" element={<Login />} />
            <Route path="/student" element={<StudentDashboard />} />
            <Route path="/students" element={<Navigate to="/student" replace />} />
            <Route path="/teacher" element={<TeacherDashboard />} />
            <Route path="/teachers" element={<Navigate to="/teacher" replace />} />
            <Route path="/parent" element={<ParentDashboard />} />
            <Route path="/parents" element={<Navigate to="/parent" replace />} />
            {/* Catch-all: redirect unknown routes to login */}
            <Route path="*" element={<Navigate to="/login" replace />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

export default App;
