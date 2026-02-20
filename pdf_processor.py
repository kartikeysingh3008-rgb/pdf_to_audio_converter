import PyPDF2


class PDFProcessor:
    def __init__(self, pdf_path):
        self.pdf_path = pdf_path
    
    def extract_text(self):
        """Extract all text from the PDF file."""
        text = ""
        
        try:
            with open(self.pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                num_pages = len(pdf_reader.pages)
                
                print(f"Processing {num_pages} pages...")
                
                for page_num in range(num_pages):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text()
                    
                    if (page_num + 1) % 10 == 0:
                        print(f"Processed {page_num + 1}/{num_pages} pages...")
                
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return ""
        
        return text
