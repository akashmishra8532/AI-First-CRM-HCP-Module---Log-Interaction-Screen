import React, { useState } from 'react'
import { useDispatch } from 'react-redux'
import { addInteraction, setLoading } from '../store/slices/interactionSlice'
import axios from 'axios'
import './StructuredForm.css'

const StructuredForm = () => {
  const dispatch = useDispatch()
  const [formData, setFormData] = useState({
    hcp_id: '',
    hcp_name: '',
    hcp_specialty: '',
    hcp_organization: '',
    interaction_type: 'visit',
    date: '',
    duration_minutes: '',
    summary: '',
    topics_discussed: '',
    follow_up_actions: '',
    sentiment: 'neutral',
    products_mentioned: '',
  })

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    dispatch(setLoading(true))

    try {
      // First create HCP if needed
      let hcpId = formData.hcp_id
      if (!hcpId && formData.hcp_name) {
        const hcpResponse = await axios.post('/api/hcps', {
          name: formData.hcp_name,
          specialty: formData.hcp_specialty,
          organization: formData.hcp_organization,
        })
        hcpId = hcpResponse.data.id
      }

      // Create interaction
      const interactionData = {
        hcp_id: parseInt(hcpId),
        interaction_type: formData.interaction_type,
        date: formData.date,
        duration_minutes: formData.duration_minutes ? parseInt(formData.duration_minutes) : null,
        summary: formData.summary,
        topics_discussed: formData.topics_discussed ? formData.topics_discussed.split(',').map(t => t.trim()) : [],
        follow_up_actions: formData.follow_up_actions ? formData.follow_up_actions.split(',').map(a => a.trim()) : [],
        sentiment: formData.sentiment,
        products_mentioned: formData.products_mentioned ? formData.products_mentioned.split(',').map(p => p.trim()) : [],
      }

      const response = await axios.post('/api/interactions', interactionData)
      dispatch(addInteraction(response.data))
      alert('Interaction logged successfully!')
      
      // Reset form
      setFormData({
        hcp_id: '',
        hcp_name: '',
        hcp_specialty: '',
        hcp_organization: '',
        interaction_type: 'visit',
        date: '',
        duration_minutes: '',
        summary: '',
        topics_discussed: '',
        follow_up_actions: '',
        sentiment: 'neutral',
        products_mentioned: '',
      })
    } catch (error) {
      console.error('Error logging interaction:', error)
      alert('Error logging interaction. Please try again.')
    } finally {
      dispatch(setLoading(false))
    }
  }

  return (
    <div className="structured-form">
      <h2>Log Interaction - Structured Form</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-section">
          <h3>Healthcare Professional Information</h3>
          <div className="form-row">
            <div className="form-group">
              <label>HCP ID</label>
              <input
                type="number"
                name="hcp_id"
                value={formData.hcp_id}
                onChange={handleChange}
                placeholder="Enter existing HCP ID"
              />
            </div>
            <div className="form-group">
              <label>HCP Name *</label>
              <input
                type="text"
                name="hcp_name"
                value={formData.hcp_name}
                onChange={handleChange}
                placeholder="Dr. John Smith"
                required={!formData.hcp_id}
              />
            </div>
          </div>
          <div className="form-row">
            <div className="form-group">
              <label>Specialty</label>
              <input
                type="text"
                name="hcp_specialty"
                value={formData.hcp_specialty}
                onChange={handleChange}
                placeholder="Cardiology, Oncology, etc."
              />
            </div>
            <div className="form-group">
              <label>Organization</label>
              <input
                type="text"
                name="hcp_organization"
                value={formData.hcp_organization}
                onChange={handleChange}
                placeholder="Hospital/Clinic name"
              />
            </div>
          </div>
        </div>

        <div className="form-section">
          <h3>Interaction Details</h3>
          <div className="form-row">
            <div className="form-group">
              <label>Interaction Type *</label>
              <select
                name="interaction_type"
                value={formData.interaction_type}
                onChange={handleChange}
                required
              >
                <option value="visit">In-Person Visit</option>
                <option value="call">Phone Call</option>
                <option value="email">Email</option>
                <option value="conference">Conference</option>
              </select>
            </div>
            <div className="form-group">
              <label>Date *</label>
              <input
                type="datetime-local"
                name="date"
                value={formData.date}
                onChange={handleChange}
                required
              />
            </div>
          </div>
          <div className="form-row">
            <div className="form-group">
              <label>Duration (minutes)</label>
              <input
                type="number"
                name="duration_minutes"
                value={formData.duration_minutes}
                onChange={handleChange}
                placeholder="30"
              />
            </div>
            <div className="form-group">
              <label>Sentiment</label>
              <select
                name="sentiment"
                value={formData.sentiment}
                onChange={handleChange}
              >
                <option value="positive">Positive</option>
                <option value="neutral">Neutral</option>
                <option value="negative">Negative</option>
              </select>
            </div>
          </div>
        </div>

        <div className="form-section">
          <h3>Interaction Content</h3>
          <div className="form-group">
            <label>Summary</label>
            <textarea
              name="summary"
              value={formData.summary}
              onChange={handleChange}
              placeholder="Brief summary of the interaction..."
              rows={3}
            />
          </div>
          <div className="form-group">
            <label>Topics Discussed (comma-separated)</label>
            <input
              type="text"
              name="topics_discussed"
              value={formData.topics_discussed}
              onChange={handleChange}
              placeholder="Product benefits, Clinical trials, Side effects"
            />
          </div>
          <div className="form-group">
            <label>Products Mentioned (comma-separated)</label>
            <input
              type="text"
              name="products_mentioned"
              value={formData.products_mentioned}
              onChange={handleChange}
              placeholder="DrugX, TherapyY"
            />
          </div>
          <div className="form-group">
            <label>Follow-up Actions (comma-separated)</label>
            <textarea
              name="follow_up_actions"
              value={formData.follow_up_actions}
              onChange={handleChange}
              placeholder="Send clinical data, Schedule follow-up meeting"
              rows={2}
            />
          </div>
        </div>

        <button type="submit" className="submit-btn">
          Log Interaction
        </button>
      </form>
    </div>
  )
}

export default StructuredForm
