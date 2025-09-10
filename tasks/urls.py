from django.urls import path
from tasks.views import ManagerDashboard, employee_dashboard, CreateTask , UpdateTask, DeleteTask, ViewTask, ViewProject,TaskDetail,dashboard, HiHowGreetings, CreateProject
urlpatterns = [
    path('manager-dashboard/', ManagerDashboard.as_view(), name="manager-dashboard"),
    path('user-dashboard/', employee_dashboard, name='user-dashboard'),
    path('create-task/', CreateTask.as_view(), name='create-task'),
    path('view_task/', ViewTask.as_view(), name='view-task'),
    path('view_project/', ViewProject.as_view(), name='view-project'),
    path('task/<int:task_id>/details/',
         TaskDetail.as_view(), name='task-details'),
    path('update-task/<int:id>/', UpdateTask.as_view(), name='update-task'),
    path('delete-task/<int:id>/', DeleteTask.as_view(), name='delete-task'),
    path('dashboard/', dashboard, name='dashboard'),
    path('greetings/', HiHowGreetings.as_view(greetings='Hi Good Day!'), name='greetings'),
    path('create-project/', CreateProject.as_view(), name='create-project'),
]
