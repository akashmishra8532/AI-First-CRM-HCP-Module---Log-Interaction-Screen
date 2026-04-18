import React from 'react'
import { Routes, Route } from 'react-router-dom'
import LogInteractionScreen from './components/LogInteractionScreen'
import './App.css'

function App() {
  return (
    <div className="App">
      <Routes>
        <Route path="/" element={<LogInteractionScreen />} />
      </Routes>
    </div>
  )
}

export default App
