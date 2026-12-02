from django.urls import path

from hr import views

urlpatterns = [
    path('',views.login_view, name='login'),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.logout_view, name="logout"),
    path("viewemployees/", views.viewemployees, name="viewemployees"),
    path("addemployee/",views.employee_create, name="employee_create"),
    path("employees/<int:id>/edit/", views.employee_update, name="employee_update"),
    path("employees/<int:id>/delete/", views.employee_delete, name="employee_delete"),
    path('leave-approval/',views.leave_approve, name="leave_approve"),
    path('leave/<int:id>/action/',views.leave_action, name="leave_action"),

    # -- Department --
    path('departments/', views.departments, name='departments'),
    path('departments/add/', views.department_create, name='department_create'),
    path('departments/edit/<int:id>/', views.department_update, name='department_update'),
    path('departments/delete/<int:id>/', views.department_delete, name='department_delete'),

    # -- Designations --
    path('designations/',views.designations, name='designations'),
    path('designations/add/', views.designation_create, name='designation_create'),
    path('designations/edit/<int:id>/', views.designation_update, name='designation_update'),
    path('designations/delete/<int:id>/', views.designation_delete, name='designation_delete'),
]