with open('DocScanner Sep 2, 2023 13-19.pdf', 'rb') as file:
    reader = PyPDF2.PdfReader(file)
    
    # Loop through each page
    for page_num in range(len(reader.pages)):
        page = reader.pages[page_num]
        text = page.extract_text()
        print(f"Page {page_num+1}:")
        print(text)