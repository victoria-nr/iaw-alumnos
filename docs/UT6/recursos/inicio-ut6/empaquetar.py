#!/usr/bin/env python3
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
base=Path(__file__).resolve().parent
source=base/'aviso-departamento'
with ZipFile(base/'aviso-departamento.zip','w',ZIP_DEFLATED) as z:
    for path in sorted(source.rglob('*')):
        if path.is_file():z.write(path,path.relative_to(base))
print('Creado aviso-departamento.zip. Instálalo y comprueba el resultado en WordPress.')
