from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import ChatRequest, ChatResponse
from langgraph_agent import agent_graph

router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    try:
        # Run the LangGraph agent with proper state initialization
        result = await agent_graph.ainvoke({
            "messages": [request.message],
            "hcp_id": request.hcp_id if request.hcp_id else 0,
            "interaction_data": {},
            "tool_calls": []
        })
        
        # Extract the final response
        final_message = result["messages"][-1]
        
        # Extract any interaction data if present
        interaction_data = result.get("interaction_data")
        
        return ChatResponse(
            response=final_message,
            interaction_data=interaction_data
        )
    except Exception as e:
        import traceback
        print(f"Error in chat endpoint: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
