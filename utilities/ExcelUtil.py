import openpyxl

def excelrows(file,sheetname):
    workbook=openpyxl.load_workbook(file)
    sheet= workbook[sheetname]
    return sheet.max_row

def excelreaddata(file,sheetname,row,column):
    workbook=openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    return sheet.cell(row,column).value

def excelwritedata(file,sheetname,row,column,data):
    workbook=openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    sheet.cell(row,column).value=data
    workbook.save(file)
    
