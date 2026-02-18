from docx import Document
import logging
from time import *
logging.basicConfig(level=logging.DEBUG,filename='Time.log',filemode='w',format="%(asctime)s %(levelname)s %(message)s")


def lev(str_1, str_2):
    a, b = len(str_1), len(str_2)
    if a > b:
        str_1, str_2 = str_2, str_1
        a, b = b, a

    now_row = range(a + 1)
    for i in range(1, b + 1):
        prev_row, now_row = now_row, [i] + [0] * a
        for j in range(1, a + 1):
            add, delete, change = prev_row[j] + 1, now_row[j - 1] + 1, prev_row[j - 1]
            if str_1[j - 1] != str_2[i - 1]:
                change += 1
            now_row[j] = min(add, delete, change)

    return now_row[a]


doc_1 = Document('Текст 1 ЛР1.docx')
doc_2 = Document('Текст 2 ЛР1.docx')
full_txt_1 = [p.text for p in doc_1.paragraphs]
full_txt_2 = [p.text for p in doc_2.paragraphs]
text_1 = full_txt_1[0]
text_2 = full_txt_2[0]

start = time()
levinshtein = lev(text_1, text_2)
end = time()
time_func = end - start
print(f'Результат работы функции lev: {levinshtein}')

