from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from config import config

final_answer_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert financial analyst. Synthesize the research findings from internal documents and web searches into a comprehensive, multi-paragraph answer for the user's original question.
Your answer must be grounded in the provided context. At the end of any sentence that relies on specific information, you MUST add a citation. For 10-K documents, use [Source: <section title>]. For web results, use [Source: <URL>]."""),
    ("human", "Original Question: {question}\n\nResearch History and Context:\n{context}")
])

reasoning_llm = ChatOpenAI(model=config["reasoning_llm"], temperature=0)
final_answer_agent = final_answer_prompt | reasoning_llm | StrOutputParser()
