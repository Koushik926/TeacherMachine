import React, { useEffect, useState } from 'react';
import API from '../api/apiClient';

export default function ParentDashboard() {
  const [pdfs, setPdfs] = useState([]);

  useEffect(() => {
    // Example: fetch uploaded pdfs of the parent (requires backend endpoint)
    API.get('/pdfs').then((r) => setPdfs(r.data)).catch(() => setPdfs([]));
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>Parent Dashboard</h2>
      <p>Child progress and uploaded materials will be shown here.</p>
      <h3>Uploaded PDFs</h3>
      <ul>
        {pdfs.map((p) => (
          <li key={p.id}>{p.filename}</li>
        ))}
      </ul>
    </div>
  );
}
