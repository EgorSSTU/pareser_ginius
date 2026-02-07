import glob
import re

txt_files_array = glob.glob("C:/Users/Egor2005/PycharmProjects/pareser_ginius/src/data/output/*")


with open(txt_files_array[0], 'r', encoding='utf-8') as f:
    g = f.read().lower()
    print(g)
    print(len(set(re.findall(r'\b\w+\b', g))))
