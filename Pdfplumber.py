#!/usr/bin/env python
# coding: utf-8

# In[3]:


#Text & Table information in pdf
import pdfplumber

pdf_path = "FlexLife.pdf"

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, start=1):
        text = page.extract_text()
        print(f"--- Page {page_num} ---")
        print(text)

        tables = page.extract_tables()
        for i, table in enumerate(tables, start=1):
            print(f"\nTable {i}:")
            for row in table:
                print(row)

