# open('filename', mode)
# Modes:
# 'r' -> read (default)
# 'a' -> append
# 'w' -> write (overwrite / create)
# 'x' -> create (error if exists)
# 't' -> text mode (default)
# 'b' -> binary mode

# 1. OPENING FILES FOR READING

# Basic open
f = open('./files/reading_file_example.txt')
print(f)   # file object
f.close()

# read() -> reads whole file as string
f = open('./files/reading_file_example.txt')
text = f.read()
print(type(text))
print(text)
f.close()

# read(n) -> reads first n characters
f = open('./files/reading_file_example.txt')
text = f.read(10)
print(text)
f.close()

# readline() -> reads only one line
f = open('./files/reading_file_example.txt')
line = f.readline()
print(line)
f.close()

# readlines() -> returns list of lines
f = open('./files/reading_file_example.txt')
lines = f.readlines()
print(lines)
f.close()

# read().splitlines() -> returns lines without \n
f = open('./files/reading_file_example.txt')
lines = f.read().splitlines()
print(lines)
f.close()

# Best way: with open(...) as f
with open('./files/reading_file_example.txt') as f:
    lines = f.read().splitlines()
    print(lines)

# 2. WRITING / APPENDING FILES

# append mode -> adds content at end
with open('./files/reading_file_example.txt', 'a') as f:
    f.write('\nThis text has to be appended at the end')

# write mode -> creates file if not exists, overwrites if exists
with open('./files/writing_file_example.txt', 'w') as f:
    f.write('This text will be written in a newly created file')


# 3. DELETING FILES


import os

# delete directly
# os.remove('./files/example.txt')

# safer way
if os.path.exists('./files/example.txt'):
    os.remove('./files/example.txt')
else:
    print('The file does not exist')

# ------------------------------
# 4. JSON FILE HANDLING
# ------------------------------

import json

# Python dictionary
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScript", "React", "Python"]
}

# JSON string
person_json = '''{
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScript", "React", "Python"]
}'''

# JSON string -> Python dictionary
person_dict = json.loads(person_json)
print(type(person_dict))
print(person_dict)
print(person_dict['name'])

# Python dictionary -> JSON string
person_json_text = json.dumps(person, indent=4)
print(type(person_json_text))
print(person_json_text)

# Save dictionary as JSON file
with open('./files/json_example.json', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=4)

# ------------------------------
# 5. CSV FILE HANDLING
# ------------------------------

import csv

with open('./files/csv_example.csv') as f:
    csv_reader = csv.reader(f, delimiter=',')
    line_count = 0

    for row in csv_reader:
        if line_count == 0:
            print(f'Column names are: {", ".join(row)}')
        else:
            print(f'{row[0]} is a teacher. He lives in {row[1]}, {row[2]}.')
        line_count += 1

    print(f'Number of lines: {line_count}')

# ------------------------------
# 6. XLSX / EXCEL FILE READING
# ------------------------------

# Need xlrd package
# pip install xlrd

import xlrd

excel_book = xlrd.open_workbook('sample.xls')
print(excel_book.nsheets)
print(excel_book.sheet_names())

# ------------------------------
# 7. XML FILE READING
# ------------------------------

import xml.etree.ElementTree as ET

tree = ET.parse('./files/xml_example.xml')
root = tree.getroot()

print('Root tag:', root.tag)
print('Attributes:', root.attrib)

for child in root:
    print('Field:', child.tag)

