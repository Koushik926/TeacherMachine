import React, { useState } from 'react';
import API from '../api/apiClient';

export default function TeacherDashboard() {
  const [text, setText] = useState('');
  const [difficulty, setDifficulty] = useState('');
  const [tags, setTags] = useState('');
  const [message, setMessage] = useState('');

  const create = async () => {
    try {
      const res = await API.post('/questions/', { text, difficulty, tags });
      setMessage('Question created: ' + res.data.id);
      setText('');
      setDifficulty('');
      setTags('');
    } catch (err) {
      setMessage(err.response?.data?.detail || 'Create failed');
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Teacher Dashboard</h2>
      <div>
        <label>Question text</label>
        <br />
        <textarea value={text} onChange={(e) => setText(e.target.value)} rows={6} style={{ width: '100%' }} />
      </div>
      <div>
        <label>Difficulty</label>
        <input value={difficulty} onChange={(e) => setDifficulty(e.target.value)} />
      </div>
      <div>
        <label>Tags (comma separated)</label>
        <input value={tags} onChange={(e) => setTags(e.target.value)} />
      </div>
      <div style={{ marginTop: 8 }}>
        <button onClick={create}>Create Question</button>
      </div>
      {message && <p>{message}</p>}
    </div>
  );
}
