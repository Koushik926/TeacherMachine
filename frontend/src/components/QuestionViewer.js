import React from 'react';

export default function QuestionViewer({ question }) {
  if (!question) return <div>Select a question</div>;
  return (
    <div style={{ padding: 12, border: '1px solid #ccc' }}>
      <h3>Question</h3>
      <p>{question.text}</p>
      <small>Difficulty: {question.difficulty}</small>
    </div>
  );
}
