import json
from rich.console import Console

from config import config
from core.state import RAGState
from agents.policy import policy_agent
from graph.nodes import get_past_context_str

console = Console()

def route_by_tool(state: RAGState) -> str:
    # Need to handle case where index is out of bounds if plan is done but loop checks?
    # Logic: plan_node sets current_step_index=0.
    current_step_index = state["current_step_index"]
    if current_step_index >= len(state["plan"].steps):
         return "finish" # Should not happen usually here but safety
         
    current_step = state["plan"].steps[current_step_index]
    return current_step.tool

def should_continue_node(state: RAGState) -> str:
    console.print("--- 🚦: Evaluating Policy ---")
    current_step_index = state["current_step_index"]
    
    if current_step_index >= len(state["plan"].steps):
        console.print("  -> Plan complete. Finishing.")
        return "finish"
    
    if current_step_index >= config["max_reasoning_iterations"]:
        console.print("  -> Max iterations reached. Finishing.")
        return "finish"

    # Check if the last retrieval step failed to find documents
    # Note: reranked_docs logic check in notebook - might need robust checking if key exists
    if not state.get("reranked_docs"):
        console.print("  -> Retrieval failed for the last step. Continuing with next step in plan.")
        return "continue"

    history = get_past_context_str(state['past_steps'])
    plan_str = json.dumps([s.dict() for s in state['plan'].steps])
    decision = policy_agent.invoke({"question": state["original_question"], "plan": plan_str, "history": history})
    console.print(f"  -> Decision: {decision.next_action} | Justification: {decision.justification}")
    
    if decision.next_action == "FINISH":
        return "finish"
    else: # CONTINUE_PLAN
        return "continue"
