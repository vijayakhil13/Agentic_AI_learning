from pathlib import Path
from typing import List,Any
from langchain_community.document_loaders import PyPDFLoader,TextLoader,CSVLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders.excel import UnstructuredExcelLoader
from langchain_community.document_loaders import JSONLoader
def load_all_documents(data_dir:str)-> List[Any]:
    """
    Load all supported files from the data directory and convert to langchain document structured
    Supported: PDF,TXT,CSV,Excel,Word,JSON    
    """
    # Use project root data folder
    data_path=Path(data_dir).resolve()
    print(f"[Debug] Data path: {data_path}")
    documents=[]
    #pdf files
    pdf_files=list(data_path.glob('**/*.pdf'))
    print(f"[Debug] found {len(pdf_files)} PDF files: {[str(f) for f in pdf_files]}")
    for pdf_file in pdf_files:
        print(f"[DEBUG] loading PDF: {pdf_file}")
        try:
            loader=PyPDFLoader(str(pdf_file))
            loaded=loader.load()
            print(f"[DEBUG] loaded {len(loaded)} PDF docs {pdf_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[Error] failed to load pdf {pdf_file}: {e}")
    # Text files
    text_files= list(data_path.glob('**/*.txt'))
    print(f"[Debug] found {len(text_files)} text files: {[str(f) for f in text_files]}")
    for text_file in text_files:
        print(f"[DEBUG] loading text: {text_file}")
        try:
            loader= TextLoader(str(text_file))
            loaded=loader.load()
            print(f"[DEBUG] loaded {len(loaded)} text files {text_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[error] failed to load text files {text_file}:{e}")
    #csv loader
    csv_files= list(data_path.glob('**/*.csv'))
    print(f"[Debug] found {len(csv_files)} csv files: {[str(f) for f in csv_files]}")
    for csv_file in csv_files:
        print(f"[DEBUG] loading csv: {csv_file}")
        try:
            loader= CSVLoader(str(csv_file))
            loaded=loader.load()
            print(f"[DEBUG] loaded {len(loaded)} csv file {csv_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[error] failed to load csv file {csv_file}:{e}")
    # excel loader
    excel_files= list(data_path.glob('**/*.xlsx'))
    print(f"[Debug] found {len(excel_files)} excel files: {[str(f) for f in excel_files]}")
    for excel_file in excel_files:
        print(f"[DEBUG] loading excel: {excel_file}")
        try:
            loader= UnstructuredExcelLoader(str(excel_file))
            loaded=loader.load()
            print(f"[DEBUG] loaded {len(loaded)} excel file {excel_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[error] failed to load excel file {excel_file}:{e}")

    return documents
