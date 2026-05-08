# loaders/document_loader.py

import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentLoader:
    """
    Handles:
    - Loading TXT documents
    - Domain metadata tagging
    - Chunking for vector storage
    """

    def __init__(self, chunk_size=500, chunk_overlap=100):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap
        )

    def load_txt_documents(self, directory_path, domain):
        """
        Loads all TXT documents from a given domain directory.
        """

        loader = DirectoryLoader(
            directory_path,
            glob="**/*.txt",
            loader_cls=lambda path: TextLoader(
                path,
                encoding="utf-8"
            )
        )

        documents = loader.load()

        # Add metadata
        for doc in documents:
            doc.metadata["domain"] = domain
            doc.metadata["source_file"] = os.path.basename(
                doc.metadata.get("source", "unknown")
            )

        return documents

    def split_documents(self, documents):
        """
        Splits documents into semantic chunks.
        """

        return self.text_splitter.split_documents(documents)

    def process_domain(self, directory_path, domain):
        """
        Full pipeline:
        Load → Metadata → Chunk
        """

        raw_docs = self.load_txt_documents(
            directory_path,
            domain
        )

        split_docs = self.split_documents(raw_docs)

        return split_docs