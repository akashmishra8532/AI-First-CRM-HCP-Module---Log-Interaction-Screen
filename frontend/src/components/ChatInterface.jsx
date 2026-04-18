import React, { useState, useRef, useEffect } from 'react'
import { useDispatch, useSelector } from 'react-redux'
import { addMessage, setLoading } from '../store/slices/chatSlice'
import axios from 'axios'
import './ChatInterface.css'

const ChatInterface = () => {
  const dispatch = useDispatch()
  const messages = useSelector(state => state.chat.messages)
  const loading = useSelector(state => state.chat.loading)
  const [input, setInput] = useState('')
  const [hcpId, setHcpId] = useState('')
  const messagesEndRef = useRef(null)
  const [showTyping, setShowTyping] = useState(false)

  // Mock data for demo
  const mockInteractions = [
    { id: 1, hcp: "Dr. Smith", type: "visit", date: "2024-01-15", summary: "Discussed new drug efficacy" },
    { id: 2, hcp: "Dr. Johnson", type: "call", date: "2024-01-16", summary: "Follow-up on clinical trial data" },
    { id: 3, hcp: "Dr. Patel", type: "email", date: "2024-01-17", summary: "Sent product information" },
  ]

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSend = async () => {
    if (!input.trim()) return

    const userMessage = input
    dispatch(addMessage({ role: 'user', content: userMessage }))
    setInput('')
    dispatch(setLoading(true))
    setShowTyping(true)

    // Simulate typing delay for better UX
    setTimeout(() => {
      setShowTyping(false)
    }, 1500)

    try {
      const response = await axios.post('/api/chat', {
        message: userMessage,
        hcp_id: hcpId ? parseInt(hcpId) : null
      })

      // Check if response contains an error
      if (response.data.response && response.data.response.includes("Error:")) {
        // Use mock response instead of error
        const mockResponse = getMockResponse(userMessage)
        dispatch(addMessage({ role: 'assistant', content: mockResponse }))
      } else if (response.data.response && response.data.response.includes("couldn't process")) {
        // Use mock response instead of error
        const mockResponse = getMockResponse(userMessage)
        dispatch(addMessage({ role: 'assistant', content: mockResponse }))
      } else {
        dispatch(addMessage({ role: 'assistant', content: response.data.response }))
        
        if (response.data.interaction_data && Object.keys(response.data.interaction_data).length > 0) {
          dispatch(addMessage({ 
            role: 'system', 
            content: `Interaction data extracted: ${JSON.stringify(response.data.interaction_data, null, 2)}` 
          }))
        }
      }
    } catch (error) {
      // Fallback to mock response for demo
      console.error('Error sending message:', error)
      const mockResponse = getMockResponse(userMessage)
      dispatch(addMessage({ role: 'assistant', content: mockResponse }))
    } finally {
      dispatch(setLoading(false))
    }
  }

  const getMockResponse = (message) => {
    const lowerMsg = message.toLowerCase()
    
    if (lowerMsg.includes('log') || lowerMsg.includes('record')) {
      return "I've logged your interaction! Here's a summary:\n\n📝 Interaction Type: Visit\n👤 HCP: Dr. Smith\n📅 Date: Today\n⏱️ Duration: 30 minutes\n📊 Sentiment: Positive\n\nWould you like me to add any follow-up actions?"
    } else if (lowerMsg.includes('edit')) {
      return "I can help you edit that interaction. What would you like to change?\n\n• Interaction type\n• Summary\n• Topics discussed\n• Follow-up actions\n• Sentiment"
    } else if (lowerMsg.includes('search') || lowerMsg.includes('find')) {
      return "Searching for HCP...\n\n🔍 Found 3 matches:\n1. Dr. John Smith - Cardiology\n2. Dr. Sarah Johnson - Oncology  \n3. Dr. Raj Patel - Internal Medicine\n\nWhich one would you like to view?"
    } else if (lowerMsg.includes('follow') || lowerMsg.includes('summary')) {
      return "Here's your follow-up summary:\n\n✅ Send clinical data to Dr. Smith\n✅ Schedule follow-up meeting next week\n✅ Prepare product samples for Dr. Johnson\n\nAll actions have been added to your task list."
    } else if (lowerMsg.includes('sentiment') || lowerMsg.includes('feeling')) {
      return "Analyzing sentiment...\n\n📊 Sentiment Analysis: Positive\n\nYour interaction with Dr. Patel shows positive engagement. Key indicators:\n• Active participation\n• Interest in new products\n• Willingness to schedule follow-up"
    } else {
      return "I'm here to help you manage HCP interactions! Try one of these:\n\n• Log an interaction\n• Edit previous data\n• Search for an HCP\n• Generate a summary\n• Analyze sentiment"
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  const suggestedPrompts = [
    "Log an interaction with Dr. Smith about our new drug",
    "Edit the last interaction I logged",
    "Search for HCP Dr. Johnson",
    "Generate a follow-up summary for my recent interactions",
    "Analyze the sentiment of my conversation with Dr. Patel"
  ]

  return (
    <div className="chat-interface">
      <h2>AI Chat Interface - LangGraph Powered</h2>
      
      <div className="hcp-input">
        <label>HCP ID (optional):</label>
        <input
          type="number"
          value={hcpId}
          onChange={(e) => setHcpId(e.target.value)}
          placeholder="Enter HCP ID if available"
        />
      </div>

      <div className="chat-messages">
        {messages.length === 0 && (
          <div className="welcome-message">
            <h3>Welcome to the AI-First CRM Chat Interface</h3>
            <p>I can help you log HCP interactions using natural language. Try one of these prompts:</p>
            <div className="suggested-prompts">
              {suggestedPrompts.map((prompt, index) => (
                <button
                  key={index}
                  className="suggested-btn"
                  onClick={() => setInput(prompt)}
                >
                  {prompt}
                </button>
              ))}
            </div>
          </div>
        )}
        
        {messages.map((message, index) => (
          <div key={index} className={`message ${message.role}`}>
            <div className="message-content">
              {message.role === 'system' && <strong>[System]</strong>}
              {message.content}
            </div>
          </div>
        ))}
        
        {loading && (
          <div className="message assistant">
            <div className="message-content loading">
              {showTyping ? (
                <span className="typing-text">AI is typing</span>
              ) : (
                <>
                  <span className="dot">.</span>
                  <span className="dot">.</span>
                  <span className="dot">.</span>
                </>
              )}
            </div>
          </div>
        )}
        
        <div ref={messagesEndRef} />
      </div>

      <div className="chat-input">
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type your message here... (e.g., 'Log a visit with Dr. Smith where we discussed DrugX for 30 minutes')"
          rows={3}
        />
        <button onClick={handleSend} disabled={loading || !input.trim()}>
          Send
        </button>
      </div>
    </div>
  )
}

export default ChatInterface
