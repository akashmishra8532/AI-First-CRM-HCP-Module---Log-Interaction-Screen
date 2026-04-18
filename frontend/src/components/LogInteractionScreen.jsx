import React, { useState } from 'react'
import { useDispatch, useSelector } from 'react-redux'
import StructuredForm from './StructuredForm'
import ChatInterface from './ChatInterface'
import ThemeToggle from './ThemeToggle'
import './LogInteractionScreen.css'

const LogInteractionScreen = () => {
  const [mode, setMode] = useState('form') // 'form' or 'chat'
  const dispatch = useDispatch()

  return (
    <div className="log-interaction-screen">
      <div className="container">
        <header className="header">
          <h1>HCP CRM</h1>
          <ThemeToggle />
          <p className="subtitle">Healthcare Professional Interaction Management System</p>
        </header>

        <div className="mode-toggle">
          <button
            className={`mode-btn ${mode === 'form' ? 'active' : ''}`}
            onClick={() => setMode('form')}
          >
            Structured Form
          </button>
          <button
            className={`mode-btn ${mode === 'chat' ? 'active' : ''}`}
            onClick={() => setMode('chat')}
          >
            AI Chat Interface
          </button>
        </div>

        <div className="content">
          {mode === 'form' ? <StructuredForm /> : <ChatInterface />}
        </div>

        <div className="info-panel">
          <h3>LangGraph AI Agent Tools</h3>
          <ul>
            <li><strong>Log Interaction:</strong> Capture interaction data using LLM for summarization and entity extraction</li>
            <li><strong>Edit Interaction:</strong> Modify previously logged interaction data</li>
            <li><strong>Search HCP:</strong> Search for Healthcare Professional information</li>
            <li><strong>Generate Follow-up Summary:</strong> Create action summaries from interactions</li>
            <li><strong>Analyze Sentiment:</strong> Analyze sentiment of HCP interactions</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default LogInteractionScreen
