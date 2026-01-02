import os
import re
import uuid
import requests
from bs4 import BeautifulSoup
# from langchain.docstore.document import Document
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import config

def download_and_parse_10k(url, doc_path_raw, doc_path_clean):
    if os.path.exists(doc_path_clean):
        print(f"Cleaned 10-K file already exists at: {doc_path_clean}")
        return

    print(f"Downloading 10-K filing from {url}...")
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    response.raise_for_status() # Ensure we got a valid response
    
    with open(doc_path_raw, 'w', encoding='utf-8') as f:
        f.write(response.text)
    print(f"Raw document saved to {doc_path_raw}")
    
    # Use BeautifulSoup to parse and clean the HTML
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Remove tables, which are often noisy for text-based RAG
    for table in soup.find_all('table'):
        table.decompose()

    # Get clean text, attempting to preserve paragraph breaks
    text = ''
    for p in soup.find_all(['p', 'div', 'span']):
        # Simple heuristic to add newlines between blocks
        text += p.get_text(strip=True) + '\n\n'
    
    # A more robust regex to clean up excessive newlines and whitespace
    clean_text = re.sub(r'\n{3,}', '\n\n', text).strip()
    clean_text = re.sub(r'\s{2,}', ' ', clean_text).strip()
    
    with open(doc_path_clean, 'w', encoding='utf-8') as f:
        f.write(clean_text)
    print(f"Cleaned text content extracted and saved to {doc_path_clean}")

def load_and_chunk_10k():
    doc_path_clean = os.path.join(config["data_dir"], "nvda_10k_2023_clean.txt")
    
    # Ensure file exists (if not, you might need to call download_and_parse_10k first)
    if not os.path.exists(doc_path_clean):
        # Default URL from notebook
        url_10k = "https://www.sec.gov/Archives/edgar/data/1045810/000104581023000017/nvda-20230129.htm"
        doc_path_raw = os.path.join(config["data_dir"], "nvda_10k_2023_raw.html")
        download_and_parse_10k(url_10k, doc_path_raw, doc_path_clean)
        
    with open(doc_path_clean, 'r', encoding='utf-8') as f:
        raw_text = f.read()

    # Create base chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    
    # Advanced metadata chunking logic
    section_pattern = r"(ITEM\s+\d[A-Z]?\.\s*.*?)(?=\nITEM\s+\d[A-Z]?\.|$)"
    section_titles = re.findall(section_pattern, raw_text, re.IGNORECASE | re.DOTALL)
    section_titles = [title.strip().replace('\n', ' ') for title in section_titles]
    
    sections_content = re.split(section_pattern, raw_text, flags=re.IGNORECASE | re.DOTALL)
    sections_content = [content.strip() for content in sections_content if content.strip() and not content.strip().lower().startswith('item ')]
    
    doc_chunks_with_metadata = []
    
    # Check if we successfully extracted sections, otherwise fallback to simple chunking
    if len(section_titles) == len(sections_content) and len(section_titles) > 0:
        for i, content in enumerate(sections_content):
            section_title = section_titles[i]
            section_chunks = text_splitter.split_text(content)
            for chunk in section_chunks:
                chunk_id = str(uuid.uuid4())
                doc_chunks_with_metadata.append(
                    Document(
                        page_content=chunk,
                        metadata={
                            "section": section_title,
                            "source_doc": doc_path_clean,
                            "id": chunk_id
                        }
                    )
                )
    else:
        # Fallback
        documents = text_splitter.create_documents([raw_text])
        for doc in documents:
            doc.metadata["id"] = str(uuid.uuid4())
            doc.metadata["source_doc"] = doc_path_clean
            doc.metadata["section"] = "Unknown"
            doc_chunks_with_metadata.append(doc)

    return doc_chunks_with_metadata
