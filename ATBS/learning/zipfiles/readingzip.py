import zipfile



example_zip = zipfile.ZipFile('example.zip')
example_zip.namelist()
['file1.txt'] file1_info = example_zip.getinfo('file1.txt')
file1_info.file_size

file1_info.compress_size

f'Compressed file is {round(file1_info.file_size / file1_info
    .compress_size, 2)}x smaller!'

'Compressed file is 515.46x smaller!'
example_zip.close()