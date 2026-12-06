import load_data as ld
import write_data as wd

ds = ld.load_vacations(r"PythonLearn\HW3\vacations_dataset.csv") # загрузка данных для обработки

print(f"Общее количество дней отпусков по файлу: {ld.total_taken_days(ds)}")
print(f"Среднее значение взятых отпусков по файлу: {ld.average_vacation_duration(ds)}")
print(f"Медианное значение взятых отпусков по файлу: {ld.median_vacation_duration(ds)}")
print(f"Сотрудник с максимально отгуляным отпуском: {ld.top_employee_by_taken_days(ds)}")

wd.export_employee_yearly_statistics(ds,"PythonLearn\HW3\output.csv") # запись в файл
