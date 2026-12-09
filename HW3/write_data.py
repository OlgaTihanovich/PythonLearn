"""Модуль с функциями записи данных в файл в разных отчетах"""

import csv
from datetime import datetime
import statistics
import itertools
import load_data as ld

def export_employee_yearly_statistics(data,output_file):  # подсчет количество взятых дней отпуска для сотрудников по годам
    data_taken = [el for el in data if el["vacation_status"] == "taken"]
    for el in data_taken:    # добавляем в словари элемент с годом
        el |= {"year": str(el["start date"].year)} 

    data_taken = sorted(data_taken, key = lambda el: (el["year"],el["name"]))    # сортируем по году и имени
    groups = itertools.groupby(data_taken, key = lambda el: (el["year"],el["name"])) # группируем потгоду и имени

    res = []
    for (year,name), group in groups:
        days = sum(ld.get_vacation_duration(el) for el in group)  # расчет количества дней отпуска по группе
        res.append({"employee": name, "year": year, "days": days})

    data_taken = sorted(data_taken, key = lambda el: el["name"])  # сортируем список по имени 
    groups = itertools.groupby(data_taken, key = lambda el: el["name"]) # группируем по имени

    for name, group in groups:
        days = sum(ld.get_vacation_duration(el) for el in group)  
        res.append({"employee": name, "year": "total", "days": days})  # добавляем словари с итоговым расчетом по сотруднику

    res = sorted(res, key = lambda el: (el["year"],el["employee"])) # сортируем весь список
    years = sorted({el["year"] for el in res if el["year"] != "total"}) # сортируем по годам
    employees = sorted({el["employee"] for el in res})          # сортируем по имени

    with open(output_file, "w", newline="", encoding="utf-8") as f:  # запись в файл
        writer = csv.writer(f)
        writer.writerow(["employee", *years, "total"])

        for name in employees:
            employee_data = {
                el["year"]: el["days"]
                for el in res
                if el["employee"] == name
            }

            writer.writerow([
                name,
                *[employee_data.get(year, 0) for year in years],
                employee_data["total"]
            ])

def export_department_yearly_statistics(data,output_file):  # подсчет количество взятых дней отпуска по департаментам по годам
    pass

def export_top_employees_report(data,output_file):  # файл с рейтингом сотрудников 
    pass

def export_department_summary(data,output_file):  # файл со сводной статистикой по департаментам 
    pass

def export_yearly_summary(data,output_file):  # файл с годовым отчетом 
    pass
