"""Inspect the primary publication's offer and final-choice workbooks."""
from pathlib import Path
import sys
from openpyxl import load_workbook

for path in sorted(Path(sys.argv[1]).glob("*.xlsx")):
    workbook=load_workbook(path,read_only=True,data_only=True)
    for sheet in workbook:
        print(path.name,sheet.title,sheet.max_row,sheet.max_column)
        for row in sheet.iter_rows(min_row=1,max_row=3,values_only=True):
            print([str(value)[:90] for value in row[:50]])
