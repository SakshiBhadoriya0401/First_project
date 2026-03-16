from django.urls import path
from .views import create_job, client_jobs, edit_job, delete_job, job_list, job_detail, my_applications, apply_job, job_applications, accept_application, reject_application, logout

urlpatterns = [
    path("create/",create_job, name ="create_job"),
    path("my_jobs",client_jobs, name ="client_jobs"),
    path('edit_job/<int:job_id>/', edit_job, name='edit_job'),
    path('delete/<int:job_id>/', delete_job, name='delete_job'),
    path('all-jobs/', job_list, name="job_list"),
    path('job/<int:job_id>/', job_detail, name="job_detail"),
    path('apply/<int:job_id>/', apply_job, name="apply_job"),
    path('my-applications/', my_applications, name="my_applications"),
    path("applications/<int:job_id>/", job_applications, name="job_applications"),
    path("accept/<int:app_id>/", accept_application, name="accept_application"),
    path("reject/<int:app_id>/", reject_application, name="reject_application"),
    path("logout/",logout, name ="logout")
]