from pathlib import Path
import zipfile

here = Path(__file__).parent          # the folder this script is in
txt_path = here / 'file1.txt'
zip_path = here / 'example.zip'

with open(txt_path, 'w', encoding='utf-8') as file_obj:
    file_obj.write('Hello' * 10000)
with zipfile.ZipFile(zip_path, 'w') as example_zip:
    example_zip.write(txt_path, arcname='file1.txt',
                      compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)