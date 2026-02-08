import React from 'react';
import ChatInterface from './components/ChatInterface';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>Todo AI Chatbot</h1>
        <p>AI-powered task management with natural language processing</p>
      </header>
      <main style={{ width: '100%', maxWidth: '800px', margin: '0 auto', padding: '20px' }}>
        <ChatInterface />
      </main>
    </div>
  );
}

export default App;