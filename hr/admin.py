from django.contrib import admin

from hr.models import Department, Designation, Employee

# Register your models here.

admin.site.register(Department)
admin.site.register(Designation)
admin.site.register(Employee)

'''
Department--> IT,Trainer,HR
Designations__> Software developer, trainer, marketing executive
'''