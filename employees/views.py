from django.http import HttpResponse
from .models import Employee

def employee_list(request):
    try:
        employees = Employee.objects.all()
        if not employees.exists():
            return HttpResponse("<h1>Сотрудники</h1><p>Нет сотрудников в базе данных. Добавьте их через <a href='/admin/'>административную панель</a>.</p>")
        
        output = "<h1>Сотрудники:</h1><ul>"
        for employee in employees:
            output += f"<li>{employee.last_name} {employee.first_name} - {employee.position} ({employee.workplace.name})</li>"
        output += "</ul>"
        output += "<p><a href='/admin/'>Добавить новых сотрудников</a></p>"
        return HttpResponse(output)
    except Exception as e:
        return HttpResponse(f"<h1>Ошибка</h1><p>{str(e)}</p>")
