import sys
import setup_env # Load env vars first
from rich.console import Console
from rich.markdown import Markdown

from config import config
from tools.data_loader import load_and_chunk_10k
from core.vector_store import knowledge_base
from graph.workflow import create_graph

console = Console()

def main():
    # 1. Initialize Knowledge Base
    console.print("[bold green]Initializing Knowledge Base...[/bold green]")
    # This will download/parse 10k if needed and return chunks
    doc_chunks = load_and_chunk_10k()
    knowledge_base.initialize(doc_chunks)
    
    # 2. Build Graph
    console.print("[bold green]Building Agent Graph...[/bold green]")
    app = create_graph()
    
    # 3. Define Query
    # Default complex query from the notebook/challenge
    complex_query = "Based on NVIDIA's 2023 10-K filing, identify their key risks related to competition. Then, find recent news (post-filing, from 2024) about AMD's AI chip strategy and explain how this new strategy directly addresses or exacerbates one of NVIDIA's stated risks."
    
    if len(sys.argv) > 1:
        complex_query = " ".join(sys.argv[1:])
        
    console.print(f"\n[bold blue]Executing Query:[/bold blue] {complex_query}\n")
    
    # 4. Run Graph
    inputs = {"original_question": complex_query}
    final_state = None
    
    print("--- Invoking Deep Thinking RAG Graph ---")
    for chunk in app.stream(inputs, stream_mode="values"):
        final_state = chunk
        # Optional: verify intermediate states here if needed
    
    print("\n--- Graph Stream Finished ---")
    
    if final_state and "final_answer" in final_state:
        console.print("\n[bold green]--- DEEP THINKING RAG FINAL ANSWER ---[/bold green]")
        console.print(Markdown(final_state["final_answer"]))
    else:
        console.print("[bold red]Failed to generate a final answer.[/bold red]")

if __name__ == "__main__":
    main()
