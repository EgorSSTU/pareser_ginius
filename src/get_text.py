import glob

def get_text(path_text):
    txt_files_array = glob.glob(path_text)
    for path in txt_files_array:
        with open(path, 'r', encoding='utf-8') as f:
            print(f.read())
            print("\n" + "=" * 50 + "\n")