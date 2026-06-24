from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_pdf_text(text, chunk_size=1000, overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ". ", " ", ""],
        chunk_size=chunk_size,
        chunk_overlap=overlap,
    )
    return splitter.split_text(text)