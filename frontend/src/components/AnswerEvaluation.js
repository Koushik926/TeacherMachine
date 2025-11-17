import React from 'react';

export default function AnswerEvaluation({ score, feedback }) {
  if (score == null && !feedback) return null;
  return (
    <div style={{ padding: 8, border: '1px solid #eee', marginTop: 8 }}>
      <h4>Evaluation</h4>
      <p><strong>Score:</strong> {score}</p>
      <p><strong>Feedback:</strong></p>
      <div style={{ whiteSpace: 'pre-wrap' }}>{feedback}</div>
    </div>
  );
}
