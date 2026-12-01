from pathlib import Path
import zipfile

here = Path(__file__).parent

with zipfile.ZipFile(here / 'example.zip') as example_zip:
    print(example_zip.namelist())
    file1_info = example_zip.getinfo('file1.txt')
    print(file1_info.file_size)
    print(file1_info.compress_size)
    ratio = round(file1_info.file_size / file1_info.compress_size, 2)
    print(f'Compressed file is {ratio}x smaller!')
