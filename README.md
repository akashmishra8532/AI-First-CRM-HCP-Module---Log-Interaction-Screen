# AI-First CRM HCP Module - Log Interaction Screen

## Overview

This is an AI-first Customer Relationship Management (CRM) system specifically designed for Healthcare Professional (HCP) interactions in the life sciences industry. The system provides field representatives with a flexible interface to log interactions with HCPs via either a structured form or a conversational AI chat interface powered by LangGraph and Groq LLM.

## Tech Stack

### Frontend
- **React 18** - UI framework
- **Redux Toolkit** - State management
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **Vite** - Build tool
- **Google Inter Font** - Typography

### Backend
- **FastAPI** - Python web framework
- **SQLAlchemy** - ORM
- **PostgreSQL/SQLite** - Database
- **LangGraph** - AI agent framework
- **LangChain** - LLM orchestration
- **Groq (gemma2-9b-it)** - LLM for AI features

## Features

### Dual Interface Modes
1. **Structured Form** - Traditional form-based interaction logging
2. **AI Chat Interface** - Conversational interface powered by LangGraph agent

### LangGraph AI Agent Tools

The system implements 5 specialized tools for HCP interaction management:

1. **Log Interaction** - Captures interaction data using LLM for:
   - Automatic summarization of conversations
   - Entity extraction (topics, products, actions)
   - Sentiment analysis
   - Duration estimation

2. **Edit Interaction** - Allows modification of logged interaction data:
   - Updates specific fields based on natural language requests
   - Maintains data integrity

3. **Search HCP** - Searches for Healthcare Professional information:
   - Finds HCPs by name or identifier
   - Retrieves HCP profiles

4. **Generate Follow-up Summary** - Creates action summaries:
   - Compiles follow-up actions from interactions
   - Prioritizes next steps

5. **Analyze Sentiment** - Analyzes interaction sentiment:
   - Determines positive, neutral, or negative sentiment
   - Helps track relationship health

## Project Structure

```
.
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── database.py             # Database configuration
│   ├── models.py               # SQLAlchemy models (HCP, Interaction)
│   ├── schemas.py              # Pydantic schemas
│   ├── langgraph_agent.py     # LangGraph agent implementation
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example           # Environment variables template
│   └── routers/
│       ├── __init__.py
│       ├── interactions.py    # Interaction CRUD endpoints
│       ├── chat.py            # AI chat endpoint
│       └── hcps.py            # HCP CRUD endpoints
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── main.jsx           # React entry point
│       ├── App.jsx            # Main app component
│       ├── store/
│       │   ├── index.js       # Redux store configuration
│       │   └── slices/
│       │       ├── interactionSlice.js
│       │       └── chatSlice.js
│       └── components/
│           ├── LogInteractionScreen.jsx
│           ├── LogInteractionScreen.css
│           ├── StructuredForm.jsx
│           ├── StructuredForm.css
│           ├── ChatInterface.jsx
│           └── ChatInterface.css
└── README.md
```

## Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your Groq API key:
```
DATABASE_URL=postgresql://user:password@localhost:5432/hcp_crm
GROQ_API_KEY=your_groq_api_key_here
```

5. Run the backend server:
```bash
python main.py
```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

### HCP Endpoints
- `POST /api/hcps/` - Create a new HCP
- `GET /api/hcps/` - List all HCPs
- `GET /api/hcps/{hcp_id}` - Get specific HCP

### Interaction Endpoints
- `POST /api/interactions/` - Log a new interaction
- `GET /api/interactions/` - List all interactions
- `GET /api/interactions/{interaction_id}` - Get specific interaction
- `PUT /api/interactions/{interaction_id}` - Update interaction
- `GET /api/interactions/hcp/{hcp_id}` - Get interactions by HCP

### Chat Endpoint
- `POST /api/chat/` - Send message to AI agent

## Database Schema

### HCP Table
- `id` - Primary key
- `name` - HCP name
- `specialty` - Medical specialty
- `organization` - Hospital/clinic name
- `email` - Contact email
- `phone` - Contact phone
- `created_at` - Timestamp

### Interaction Table
- `id` - Primary key
- `hcp_id` - Foreign key to HCP
- `interaction_type` - Type (visit, call, email, conference)
- `date` - Interaction date/time
- `duration_minutes` - Duration in minutes
- `summary` - Interaction summary
- `topics_discussed` - JSON array of topics
- `follow_up_actions` - JSON array of actions
- `sentiment` - Sentiment (positive, neutral, negative)
- `products_mentioned` - JSON array of products
- `created_at` - Timestamp
- `updated_at` - Timestamp

## LangGraph Agent Architecture

The LangGraph agent follows a state-based workflow:

1. **State Management** - Maintains conversation history, HCP ID, interaction data, and tool calls
2. **Tool Routing** - Intelligently routes to appropriate tools based on user intent
3. **LLM Integration** - Uses gemma2-9b-it model via Groq for natural language processing
4. **Tool Execution** - Executes 5 specialized tools for HCP interaction management
5. **Response Generation** - Provides helpful responses and confirms actions

### Tool Flow

```
User Input → Route Tools → Execute Tool → Generate Response → User
                ↓
         - Log Interaction
         - Edit Interaction
         - Search HCP
         - Generate Follow-up Summary
         - Analyze Sentiment
```

## Usage Examples

### Using Structured Form
1. Select "Structured Form" mode
2. Fill in HCP information (name, specialty, organization)
3. Select interaction type (visit, call, email, conference)
4. Enter interaction details (date, duration, summary)
5. Add topics discussed, products mentioned, and follow-up actions
6. Click "Log Interaction" to save

### Using AI Chat Interface
1. Select "AI Chat Interface" mode
2. Optionally enter HCP ID
3. Type natural language commands:
   - "Log an interaction with Dr. Smith about our new drug"
   - "Edit the last interaction to change the sentiment to positive"
   - "Search for HCP Dr. Johnson"
   - "Generate a follow-up summary for my recent interactions"
   - "Analyze the sentiment of my conversation with Dr. Patel"

## Key Features

### AI-Powered Interaction Logging
- Natural language processing for interaction extraction
- Automatic entity recognition (topics, products, actions)
- Sentiment analysis for relationship tracking
- Smart duration estimation

### Flexible Data Entry
- Choose between structured form or conversational interface
- Switch between modes seamlessly
- Edit previously logged interactions
- Search and retrieve HCP information

### Field Representative Focused
- Designed for life sciences field representatives
- Streamlined workflow for efficient interaction logging
- Mobile-responsive design
- Quick access to follow-up actions

## Environment Variables

- `DATABASE_URL` - Database connection string
- `GROQ_API_KEY` - Groq API key for LLM access

## Development

### Adding New Tools
To add a new LangGraph tool:

1. Define the tool function in `langgraph_agent.py`
2. Add the tool to the workflow graph
3. Update the routing logic in `route_tools()`
4. Add edge from tool node back to response generation

### Extending the Schema
To add new fields to the interaction model:

1. Update `models.py` to add new columns
2. Update `schemas.py` to add new Pydantic fields
3. Update frontend form components to include new fields
4. Update LangGraph extraction prompt to include new fields

## License

This project is created for assignment purposes.

## Contact

For questions or support, please refer to the assignment documentation.
