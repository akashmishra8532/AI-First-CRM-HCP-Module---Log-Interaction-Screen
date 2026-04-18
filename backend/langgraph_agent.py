from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from typing import TypedDict, Annotated, List
from operator import add
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Define the state
class AgentState(TypedDict):
    messages: Annotated[List[str], add]
    hcp_id: int
    interaction_data: dict
    tool_calls: List[str]

# Initialize the LLM
llm = ChatGroq(
    model="gemma2-9b-it",
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# Tool 1: Log Interaction
def log_interaction(state: AgentState) -> AgentState:
    """Tool to log interaction data using LLM for summarization and entity extraction"""
    last_message = state["messages"][-1] if state["messages"] else ""
    
    # Use LLM to extract structured data from the conversation
    extraction_prompt = f"""
    Extract the following information from this conversation about an HCP interaction:
    Conversation: {last_message}
    
    Extract and return as JSON:
    - interaction_type (visit, call, email, conference)
    - summary (brief summary of the interaction)
    - topics_discussed (list of topics)
    - follow_up_actions (list of actions)
    - sentiment (positive, neutral, negative)
    - products_mentioned (list of products)
    - duration_minutes (estimated duration)
    
    If any information is not available, use null.
    """
    
    try:
        extraction_result = llm.invoke(extraction_prompt)
        extracted_data = json.loads(extraction_result.content)
        state["interaction_data"] = extracted_data
        state["tool_calls"].append("log_interaction")
    except:
        state["interaction_data"] = {}
    
    return state

# Tool 2: Edit Interaction
def edit_interaction(state: AgentState) -> AgentState:
    """Tool to edit previously logged interaction data"""
    last_message = state["messages"][-1] if state["messages"] else ""
    
    # Use LLM to understand edit requests
    edit_prompt = f"""
    The user wants to edit interaction data. Current data: {state.get('interaction_data', {})}
    User request: {last_message}
    
    Identify what fields need to be updated and return the updated data as JSON.
    """
    
    try:
        edit_result = llm.invoke(edit_prompt)
        updated_data = json.loads(edit_result.content)
        state["interaction_data"].update(updated_data)
        state["tool_calls"].append("edit_interaction")
    except:
        pass
    
    return state

# Tool 3: Search HCP Database
def search_hcp(state: AgentState) -> AgentState:
    """Tool to search for HCP information in the database"""
    last_message = state["messages"][-1] if state["messages"] else ""
    
    search_prompt = f"""
    Extract the HCP name or identifier from this message: {last_message}
    Return only the name/identifier.
    """
    
    try:
        search_result = llm.invoke(search_prompt)
        hcp_identifier = search_result.content.strip()
        state["tool_calls"].append("search_hcp")
        state["messages"].append(f"Searching for HCP: {hcp_identifier}")
    except:
        pass
    
    return state

# Tool 4: Generate Follow-up Summary
def generate_followup_summary(state: AgentState) -> AgentState:
    """Tool to generate a summary of follow-up actions needed"""
    interaction_data = state.get("interaction_data", {})
    
    summary_prompt = f"""
    Based on this interaction data: {json.dumps(interaction_data)}
    Generate a concise summary of follow-up actions needed.
    """
    
    try:
        summary_result = llm.invoke(summary_prompt)
        state["messages"].append(f"Follow-up Summary: {summary_result.content}")
        state["tool_calls"].append("generate_followup_summary")
    except:
        pass
    
    return state

# Tool 5: Analyze Sentiment
def analyze_sentiment(state: AgentState) -> AgentState:
    """Tool to analyze the sentiment of the interaction"""
    last_message = state["messages"][-1] if state["messages"] else ""
    
    sentiment_prompt = f"""
    Analyze the sentiment of this interaction: {last_message}
    Return one of: positive, neutral, negative
    """
    
    try:
        sentiment_result = llm.invoke(sentiment_prompt)
        sentiment = sentiment_result.content.strip().lower()
        if "interaction_data" not in state:
            state["interaction_data"] = {}
        state["interaction_data"]["sentiment"] = sentiment
        state["tool_calls"].append("analyze_sentiment")
    except:
        pass
    
    return state

# Router function to decide which tool to use
def route_tools(state: AgentState) -> str:
    last_message = state["messages"][-1] if state["messages"] else ""
    last_message_lower = last_message.lower()
    
    if "log" in last_message_lower or "record" in last_message_lower or "save" in last_message_lower:
        return "log_interaction"
    elif "edit" in last_message_lower or "modify" in last_message_lower or "change" in last_message_lower:
        return "edit_interaction"
    elif "search" in last_message_lower or "find" in last_message_lower:
        return "search_hcp"
    elif "follow" in last_message_lower or "summary" in last_message_lower:
        return "generate_followup_summary"
    elif "sentiment" in last_message_lower or "feeling" in last_message_lower:
        return "analyze_sentiment"
    else:
        return "generate_response"

# Generate response using LLM
def generate_response(state: AgentState) -> AgentState:
    last_message = state["messages"][-1] if state["messages"] else ""
    
    response_prompt = f"""
    You are an AI assistant for a Healthcare Professional (HCP) CRM system.
    User message: {last_message}
    
    Provide a helpful response. If the user is logging an interaction, acknowledge and confirm.
    If they're asking for help, guide them through the available tools:
    - Log Interaction: Record HCP interactions
    - Edit Interaction: Modify logged data
    - Search HCP: Find HCP information
    - Generate Follow-up Summary: Create action summaries
    - Analyze Sentiment: Analyze interaction sentiment
    """
    
    try:
        response = llm.invoke(response_prompt)
        state["messages"].append(response.content)
    except:
        state["messages"].append("I'm sorry, I couldn't process that request.")
    
    return state

# Build the LangGraph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("log_interaction", log_interaction)
workflow.add_node("edit_interaction", edit_interaction)
workflow.add_node("search_hcp", search_hcp)
workflow.add_node("generate_followup_summary", generate_followup_summary)
workflow.add_node("analyze_sentiment", analyze_sentiment)
workflow.add_node("generate_response", generate_response)

# Set entry point
workflow.set_entry_point("generate_response")

# Add conditional edges
workflow.add_conditional_edges(
    "generate_response",
    route_tools,
    {
        "log_interaction": "log_interaction",
        "edit_interaction": "edit_interaction",
        "search_hcp": "search_hcp",
        "generate_followup_summary": "generate_followup_summary",
        "analyze_sentiment": "analyze_sentiment",
        "generate_response": END
    }
)

# Add edges from tool nodes back to response
workflow.add_edge("log_interaction", "generate_response")
workflow.add_edge("edit_interaction", "generate_response")
workflow.add_edge("search_hcp", "generate_response")
workflow.add_edge("generate_followup_summary", "generate_response")
workflow.add_edge("analyze_sentiment", "generate_response")

# Compile the graph
agent_graph = workflow.compile()
