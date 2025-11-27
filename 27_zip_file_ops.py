import zipfile
with zipfile.ZipFile('example.zip','w') as z:
    z.writestr('hello.txt','world')
print('created example.zip')