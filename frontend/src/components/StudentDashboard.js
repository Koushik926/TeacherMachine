import React, { useEffect, useState } from 'react';
import API from '../api/apiClient';

export default function StudentDashboard() {
  const [questions, setQuestions] = useState([]);
  const [answer, setAnswer] = useState('');
  const [selected, setSelected] = useState(null);
  const [result, setResult] = useState(null);

  useEffect(() => {
    API.get('/questions/').then((r) => setQuestions(r.data)).catch(() => setQuestions([]));
  }, []);

  const submit = async () => {
    if (!selected) return;
    try {
      const res = await API.post(`/questions/${selected}/answers`, { text: answer });
      setResult(res.data);
    } catch (err) {
      setResult({ error: err.response?.data || 'Submission failed' });
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Student Dashboard</h2>
      <div style={{ display: 'flex', gap: 20 }}>
        <div style={{ flex: 1 }}>
          <h3>Questions</h3>
          <ul>
            {questions.map((q) => (
              <li key={q.id}>
                <button onClick={() => setSelected(q.id)}>{q.text.slice(0, 80)}</button>
              </li>
            ))}
          </ul>
        </div>
        <div style={{ flex: 1 }}>
          <h3>Answer</h3>
          <textarea value={answer} onChange={(e) => setAnswer(e.target.value)} rows={8} style={{ width: '100%' }} />
          <div style={{ marginTop: 8 }}>
            <button onClick={submit}>Submit Answer</button>
          </div>
          {result && (
            <div style={{ marginTop: 12 }}>
              <h4>Result</h4>
              <pre>{JSON.stringify(result, null, 2)}</pre>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
