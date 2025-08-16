from django.http import HttpResponse
from .models import Countries, Employees

def orm_list(request):
    queryset = Countries.objects.filter(region_id = 1)
    queryset2 = Employees.objects.order_by("-salary")
    queryset3 = Employees.objects.order_by("-salary").first()

    print(queryset.query)

    employees_table = ""
    for i in queryset2:
        employees_table += f"<li>{i.first_name} {i.salary} </li>"

    salary_max = ""
    if  queryset3:
        salary_max += f"<li>{queryset3.first_name} {queryset3.salary} </li>"

    country_list = ""
    for c in queryset:
        country_list += f"<li>{c.country_name}</li>"
    return HttpResponse(f"<h2>Employee salary maximum</h2><ul>{salary_max}</ul><h2>Employees</h2><ol>{employees_table}</ol><h2>Countries</h2><ol>{country_list}</ol>")



