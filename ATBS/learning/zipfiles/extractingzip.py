from pathlib import Path
import zipfile

here = Path(__file__).parent

with zipfile.ZipFile(here / 'example.zip') as example_zip:
    example_zip.extractall(here / 'extracted')
    print('Extracted:', example_zip.namelist())