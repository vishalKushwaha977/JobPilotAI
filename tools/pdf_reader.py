from pypdf import PdfReader

class PDFReader:
    @staticmethod
    def read(path):
        reader = PdfReader(path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"
        return text