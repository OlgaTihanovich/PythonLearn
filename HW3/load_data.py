"""Модуль для загрузки данных из файла и функции с расчетами на загруженных данных """

import csv
from datetime import datetime
import statistics
import itertools

def load_vacations(filename):     #  загрузка данных из файла
    with open(filename) as f:
        reader = csv.DictReader(f)
        lst = []
        for el in reader:         #  меняем формат полей с датами
            el["start date"] = datetime.strptime(el["start date"],"%m/%d/%Y").date()
            el["end date"] = datetime.strptime(el["end date"],"%m/%d/%Y").date()
            lst.append(el)
    return(lst)

def get_vacation_duration(vacation):  #  расчет длительности отпуска по человеку
    return((vacation["end date"]-vacation["start date"]).days + 1)

def total_taken_days(data):  # расчет общего количества дней всех взятых отпусков
    s = 0
    for el in data:
        if el["vacation_status"] == "taken":
            s += get_vacation_duration(el)
    return(s)

def average_vacation_duration(data):      #  расчет среднего значения взятых отпусков
    data_taken = [get_vacation_duration(el) for el in data if el["vacation_status"] == "taken"]
    return(statistics.mean(data_taken))

def median_vacation_duration(data):       #  расчет медианного значения взятых отпусков
    data_taken = [get_vacation_duration(el) for el in data if el["vacation_status"] == "taken"]
    return(statistics.median(data_taken))

def top_employee_by_taken_days(data):     # сотрудник с максимальным взятым отпуском
    data_taken = [el for el in data if el["vacation_status"] == "taken"]
    data_taken = sorted(data_taken, key = lambda el: el["name"])
    groups = itertools.groupby(data_taken, key = lambda el: el["name"])

    res = []
    for name, group in groups:
        days = sum(get_vacation_duration(el) for el in group)
        res.append((name,days))
    return(max(res,key = lambda x: x[1]))
    

def department_with_most_taken_days(data):  # департамент с максимально использованными отпусками
    data_taken = [el for el in data if el["vacation_status"] == "taken"]
    data_taken = sorted(data_taken, key = lambda el: el["department"])
    groups = itertools.groupby(data_taken, key = lambda el: el["department"])
    
    res = []
    for dep, group in groups:
        days = sum(get_vacation_duration(el) for el in group)
        res.append((dep,days))
        return(max(res,key = lambda x: x[1]))

def total_planned_days(data):  # расчет общего количество запрланированных дней по всему файлу
    s = 0
    for el in data:
        if el["vacation_status"] == "planned":
            s += get_vacation_duration(el)
    return(s)

def nearest_planned_vacation(data):
    pass

def longest_vacation(data):
    pass
