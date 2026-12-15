from pathlib import Path
import re
from typing import List

from pymupdf import open


def extract_paragraphs(pdf_path: str | Path) -> List[str]:
    """this function takes a pdf path as an input and returns the list of the paragraphs of the pdf file"""
    
    document = open(pdf_path)
    
    paragraphs = []
    for page in document:
        blocks = page.get_text("blocks")
        sorted_blocks = sorted(blocks, key=lambda block:(block[1], block[0]))
        
        for block in sorted_blocks:
            block_text = block[4]
            block_text = re.sub(r"\r+", " ", block_text).strip()
            
            if block_text:
                paragraphs.append(block_text)
                
        return paragraphs