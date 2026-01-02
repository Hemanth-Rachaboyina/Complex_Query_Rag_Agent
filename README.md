# 🧠 Deep Thinking RAG Agent

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-🦜-green.svg)](https://python.langchain.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-🕸️-orange.svg)](https://langchain-ai.github.io/langgraph/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **A Production-Grade Autonomous RAG System with Multi-Source Intelligence and Self-Critique**

Transform complex, multi-hop queries into comprehensive answers by combining internal knowledge bases with real-time web search through an intelligent, self-correcting reasoning engine.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [How It Works](#-how-it-works)
- [Configuration](#-configuration)
- [Evaluation Results](#-evaluation-results)
- [Advanced Usage](#-advanced-usage)
- [Production Considerations](#-production-considerations)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

**Deep Thinking RAG Agent** is an advanced Retrieval-Augmented Generation (RAG) system that goes beyond traditional "shallow" RAG pipelines. Built from the ground up using **LangChain** and **LangGraph**, this system implements a cyclical, stateful reasoning loop that can:

- 🎯 **Decompose complex queries** into structured, multi-step research plans
- 🔍 **Adaptively select retrieval strategies** (vector, keyword, or hybrid search)
- 🌐 **Access multiple knowledge sources** (internal documents + live web search)
- 🤔 **Self-critique and iterate** until a comprehensive answer is achieved
- 📊 **Provide full provenance** with citations from all sources

### The Problem It Solves

Traditional RAG systems fail when faced with queries that require:
- Information from multiple disparate sources
- Multi-hop reasoning and synthesis
- Up-to-date external knowledge beyond static documents
- Complex analytical comparisons

This system was designed to excel at exactly these challenging scenarios.

---

## ✨ Key Features

### 🧩 **Intelligent Query Decomposition**
- **Tool-Aware Planning Agent**: Automatically breaks down complex questions into sequential sub-questions
- **Dynamic Tool Selection**: Decides whether to search internal documents (`search_10k`) or the web (`search_web`) for each step

### 🔎 **Multi-Stage Adaptive Retrieval**
- **Retrieval Supervisor**: LLM-powered router that selects the optimal strategy (vector/keyword/hybrid) per query
- **Metadata-Filtered Search**: Leverages document structure (e.g., "Item 1A. Risk Factors") for precision
- **Cross-Encoder Reranking**: Uses state-of-the-art reranking models for high-precision document selection
- **Contextual Distillation**: Synthesizes retrieved chunks into clean, coherent context

### 🌐 **Multi-Source Knowledge Integration**
- **Internal Knowledge Base**: Vector store with BM25 and semantic search over structured documents
- **Web Search Integration**: Tavily API for real-time external information retrieval
- **Unified Processing Pipeline**: Both sources flow through the same reranking and compression stages

### 🔄 **Self-Critique & Autonomous Reasoning**
- **Reflection Agent**: Summarizes findings after each research step
- **Policy Agent (LLM-as-Judge)**: Evaluates progress and decides to continue or finish
- **Robust Stopping Criteria**: Plan completion, policy decision, or max iteration safeguards

### 📚 **Production-Ready Features**
- **Full Provenance & Citations**: Every claim is backed by source references (document sections or URLs)
- **LangSmith Tracing**: Complete observability of the reasoning process
- **Modular Architecture**: Clean separation of concerns for easy extension and testing
- **Quantitative Evaluation**: Built-in RAGAs evaluation framework

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Query                               │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
                    ┌───────────────┐
                    │  Plan Node    │ ◄──┐
                    │  (Planner)    │    │
                    └───────┬───────┘    │
                            │            │
                    ┌───────▼────────┐   │
                    │  Route by Tool │   │
                    └───┬────────┬───┘   │
                        │        │       │
           ┌────────────┘        └────────────┐
           │                                  │
    ┌──────▼──────┐                   ┌──────▼──────┐
    │ Retrieve    │                   │ Web Search  │
    │ from 10-K   │                   │ Node        │
    │ (Adaptive)  │                   │ (Tavily)    │
    └──────┬──────┘                   └──────┬──────┘
           │                                  │
           └────────────┬────────────────────┘
                        │
                 ┌──────▼──────┐
                 │  Rerank     │
                 │ (Cross-Enc) │
                 └──────┬──────┘
                        │
                 ┌──────▼──────┐
                 │  Compress   │
                 │ (Distiller) │
                 └──────┬──────┘
                        │
                 ┌──────▼──────┐
                 │  Reflect    │
                 │ (Summary)   │
                 └──────┬──────┘
                        │
                 ┌──────▼──────┐
                 │  Policy     │
                 │  Decision   │
                 └──┬────────┬─┘
                    │        │
         CONTINUE ──┘        └── FINISH
            (loop back)           │
                                  ▼
                          ┌───────────────┐
                          │ Final Answer  │
                          │ (with cites)  │
                          └───────────────┘
```

### Core Components

1. **Agents** (`agents/`): Specialized LLM-powered decision makers
   - `planner.py`: Query decomposition and tool assignment
   - `supervisor.py`: Retrieval strategy selection
   - `rewriter.py`: Query optimization for search
   - `distiller.py`: Context compression
   - `reflection.py`: Step summarization
   - `policy.py`: Continue/finish decision making
   - `final_answer.py`: Citation-backed answer generation

2. **Core** (`core/`): Retrieval infrastructure
   - `state.py`: TypedDict definitions for graph state
   - `vector_store.py`: Multi-strategy search (vector, BM25, hybrid)
   - `retrieval.py`: Reranking and document processing

3. **Graph** (`graph/`): LangGraph orchestration
   - `nodes.py`: Graph node implementations
   - `edges.py`: Conditional routing logic
   - `workflow.py`: Graph assembly and compilation

4. **Tools** (`tools/`): External integrations
   - `data_loader.py`: 10-K document downloading and parsing
   - `web_search.py`: Tavily web search wrapper

---

## 📁 Project Structure

```
Deep_Thinking_rag_agent/
├── agents/                 # LLM-powered decision agents
│   ├── planner.py         # Query decomposition
│   ├── supervisor.py      # Retrieval strategy router
│   ├── rewriter.py        # Query optimization
│   ├── distiller.py       # Context compression
│   ├── reflection.py      # Step summarization
│   ├── policy.py          # Continue/finish logic
│   └── final_answer.py    # Answer generation
├── core/                   # Retrieval infrastructure
│   ├── state.py           # State definitions
│   ├── vector_store.py    # Multi-strategy search
│   └── retrieval.py       # Reranking pipeline
├── graph/                  # LangGraph workflow
│   ├── nodes.py           # Graph nodes
│   ├── edges.py           # Routing logic
│   └── workflow.py        # Graph assembly
├── tools/                  # External tools
│   ├── data_loader.py     # Document processing
│   └── web_search.py      # Web search integration
├── data/                   # Knowledge base storage
├── vector_store/           # ChromaDB persistence
├── config.py              # Central configuration
├── setup_env.py           # Environment setup
├── main.py                # CLI entry point
├── deepRAG.ipynb          # Complete tutorial notebook
├── requirements.txt       # Dependencies
└── README.md              # This file
```

---

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher
- OpenAI API key
- Tavily API key (for web search)
- LangSmith API key (optional, for tracing)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent.git
cd Complex_Query_Rag_Agent
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
LANGSMITH_API_KEY=your_langsmith_api_key_here  # Optional
LANGSMITH_TRACING=true                          # Optional
LANGSMITH_PROJECT=Deep-Thinking-RAG             # Optional
```

Or set them manually when running the script (it will prompt you).

---

## 🎯 Quick Start

### Running the Agent

```bash
python main.py
```

This will execute the default complex query:

> "Based on NVIDIA's 2023 10-K filing, identify their key risks related to competition. Then, find recent news (post-filing, from 2024) about AMD's AI chip strategy and explain how this new strategy directly addresses or exacerbates one of NVIDIA's stated risks."

### Custom Query

```bash
python main.py "Your custom question here"
```

### Using the Jupyter Notebook

For a complete, step-by-step walkthrough with detailed explanations:

```bash
jupyter notebook deepRAG.ipynb
```

The notebook includes:
- Baseline RAG implementation (to demonstrate failure)
- Complete Deep Thinking RAG construction
- Side-by-side comparison
- RAGAs evaluation framework
- Production optimization strategies

---

## 🔍 How It Works

### Example Execution Flow

**Query**: *"Based on NVIDIA's 2023 10-K filing, identify their key risks related to competition. Then, find recent news about AMD's AI chip strategy and explain how this addresses NVIDIA's risks."*

#### Step 1: Planning
```
🧠 Planner Agent decomposes query into:
  Step 1: [search_10k] "What are NVIDIA's competitive risks?"
          → Section: "Item 1A. Risk Factors"
  Step 2: [search_web] "AMD AI chip strategy 2024"
  Step 3: [search_10k] "How does AMD's strategy impact NVIDIA's risks?"
```

#### Step 2: Retrieval (Step 1)
```
🔍 Retrieval from 10-K:
  → Query Rewriter: Optimizes sub-question with keywords
  → Supervisor: Selects "hybrid_search" strategy
  → Retrieves 10 documents from "Risk Factors" section
```

#### Step 3: Reranking & Compression
```
🎯 Cross-Encoder reranks to top 3 documents
✂️ Distiller synthesizes into clean context
🤔 Reflection: "NVIDIA faces intense competition and rapid tech change"
```

#### Step 4: Policy Decision
```
🚦 Policy Agent: "CONTINUE_PLAN" (need external info)
```

#### Step 5: Web Search (Step 2)
```
🌐 Web Search:
  → Tavily API retrieves latest AMD news
  → Rerank & compress web results
  → Reflection: "AMD launched MI300X to compete with NVIDIA H100"
```

#### Step 6: Final Synthesis
```
🚦 Policy Agent: "FINISH" (all info gathered)
✅ Final Answer Agent:
  → Synthesizes findings from both sources
  → Adds citations: [Source: Item 1A. Risk Factors] and [Source: URL]
  → Generates comprehensive analytical answer
```

---

## ⚙️ Configuration

Edit `config.py` to customize:

```python
config = {
    "data_dir": "./data",
    "vector_store_dir": "./vector_store",
    "llm_provider": "openai",
    "reasoning_llm": "gpt-4o",           # For complex reasoning
    "fast_llm": "gpt-4o-mini",           # For simple tasks
    "embedding_model": "text-embedding-3-small",
    "reranker_model": "cross-encoder/ms-marco-MiniLM-L-6-v2",
    "max_reasoning_iterations": 7,       # Safety limit
    "top_k_retrieval": 10,               # Initial recall
    "top_n_rerank": 3,                   # Final precision
}
```

---

## 📊 Evaluation Results

Quantitative comparison using **RAGAs** metrics on the challenge query:

| Metric               | Vanilla RAG | Deep Thinking RAG | Improvement |
|---------------------|-------------|-------------------|-------------|
| **Context Precision** | 0.50        | 1.00              | +100%       |
| **Context Recall**    | 0.33        | 1.00              | +203%       |
| **Faithfulness**      | 1.00        | 1.00              | Maintained  |
| **Answer Correctness**| 0.40        | 0.99              | +148%       |

### Key Insights

- **Context Precision**: Deep Thinking RAG achieved perfect precision by using adaptive retrieval strategies
- **Context Recall**: Multi-source access (10-K + web) ensured all necessary information was retrieved
- **Answer Correctness**: Nearly perfect score due to successful synthesis across sources

---

## 🎓 Advanced Usage

### Adding Custom Document Sources

```python
from tools.data_loader import load_and_chunk_10k
from core.vector_store import knowledge_base

# Load your custom documents
custom_chunks = load_custom_documents("path/to/docs")
knowledge_base.initialize(custom_chunks)
```

### Extending with New Tools

Add new tools in `tools/` and update the planner's tool options:

```python
# In agents/planner.py
tool: Literal["search_10k", "search_web", "your_new_tool"]
```

### Custom Retrieval Strategies

Modify `core/retrieval.py` to add new search methods:

```python
def your_custom_search(query: str, k: int = 10):
    # Your implementation
    return documents
```

---

## 🏭 Production Considerations

### Implemented Features

✅ **LangSmith Tracing**: Full observability of reasoning chains  
✅ **Modular Architecture**: Easy to test and extend  
✅ **Error Handling**: Graceful degradation on retrieval failures  
✅ **Citation System**: Full provenance for trust and verification  

### Recommended Enhancements

- **Caching**: Implement LLM response caching for repeated queries
- **Async Processing**: Use async/await for parallel tool execution
- **Rate Limiting**: Add retry logic for API calls
- **Learned Policies**: Train smaller models on LangSmith traces (see DeepRAG paper)
- **Multi-Document Corpus**: Extend to handle multiple document types

### Scaling Strategies

1. **Vector Store**: Migrate from ChromaDB to Pinecone/Weaviate for production scale
2. **Compute**: Deploy on GPU instances for faster reranking
3. **Monitoring**: Integrate with Prometheus/Grafana for metrics
4. **Cost Optimization**: Use GPT-4o-mini for non-critical reasoning steps

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **LangChain & LangGraph**: For the powerful orchestration framework
- **RAGAs**: For the evaluation framework
- **Tavily**: For the web search API
- **DeepRAG Paper**: For inspiration on learned policies and MDP formulation

---

## 📧 Contact

**Hemanth Rachaboyina**

- GitHub: [@Hemanth-Rachaboyina](https://github.com/Hemanth-Rachaboyina)
- Project Link: [https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent](https://github.com/Hemanth-Rachaboyina/Complex_Query_Rag_Agent)

---

## 🌟 Star History

If you find this project useful, please consider giving it a ⭐️!

---

**Built with ❤️ using LangChain, LangGraph, and the power of autonomous reasoning**
