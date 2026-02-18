import Levenshtein
from docx import Document
from time import *
import logging
logging.basicConfig(level=logging.DEBUG,filename='Time.log',filemode='w',format="%(asctime)s %(levelname)s %(message)s")


doc_1 = Document('Текст 1 ЛР1.docx')
doc_2 = Document('Текст 2 ЛР1.docx')
full_txt_1 = [p.text for p in doc_1.paragraphs]
full_txt_2 = [p.text for p in doc_2.paragraphs]
text_1 = full_txt_1[0]
text_2 = full_txt_2[0]

start = time()
lev = Levenshtein.distance(text_1, text_2)
end = time()
time_py_lev = end - start
print(f'Результат работы python-Levenshtein: {lev}')

