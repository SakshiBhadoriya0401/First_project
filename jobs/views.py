from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Job, Application
from .forms import JobForm, ApplicationForm # MAIN: added main branch comment
from .forms import JobForm, ApplicationForm # FEATURE: added feature branch comment

@login_required
def create_job(request):
    if request.user.user_type != 'Client':
        return HttpResponseForbidden("Only clients can create jobs.")

    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.save()
            return redirect('client_jobs')
    else:
        form = JobForm()

    return render(request, 'jobs/create_job.html', {'form': form})

@login_required
def client_jobs(request):
    jobs = Job.objects.filter(user=request.user)
    return render(request, 'jobs/client_jobs.html', {'jobs': jobs})

@login_required
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, user=request.user)

    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('client_jobs')
    else:
        form = JobForm(instance=job)

    return render(request, 'jobs/create_job.html', {'form': form})

@login_required
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if job.user != request.user:
        return HttpResponseForbidden("You are not allowed to delete this job.")

    job.delete()
    return redirect('client_jobs')

@login_required
def job_list(request):

    jobs = Job.objects.filter(status="open")
    applications = Application.objects.filter(user=request.user)

    return render(request, "jobs/job_list.html", {"jobs": jobs,"applications": applications})

@login_required
def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    # Check if current user has applied to this job
    application = None
    if request.user.user_type != 'Client':  # Only for freelancers
        application = Application.objects.filter(job=job, user=request.user).first()

    return render(request, "jobs/job_detail.html", {
        "job": job,
        "application": application
    })

@login_required
def apply_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    # prevent applying twice
    if Application.objects.filter(job=job, user=request.user).exists():
        return HttpResponseForbidden("You already applied to this job.")

    if request.method == "POST":

        form = ApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)

            application.job = job
            application.user = request.user

            application.save()

            return redirect("my_applications")

    else:
        form = ApplicationForm()

    return render(request, "jobs/apply_job.html", {"form": form, "job": job})

@login_required
def my_applications(request):

    applications = Application.objects.filter(user=request.user)

    return render(request, "jobs/my_applications.html", {"applications": applications})

@login_required
def job_applications(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    # only job owner (client) can see applications
    if job.user != request.user:
        return HttpResponseForbidden("You are not allowed to view these applications.")

    applications = Application.objects.filter(job=job)

    return render(request, "jobs/job_applications.html", {"job": job, "applications": applications})

@login_required
def accept_application(request, app_id):

    application = get_object_or_404(Application, id=app_id)

    if application.job.user != request.user:
        return HttpResponseForbidden("You cannot accept this application.")

    application.status = "accepted"
    application.save()

    return redirect("job_applications", job_id=application.job.id)

@login_required
def reject_application(request, app_id):

    application = get_object_or_404(Application, id=app_id)

    if application.job.user != request.user:
        return HttpResponseForbidden("You cannot reject this application.")

    application.status = "rejected"
    application.save()

    return redirect("job_applications", job_id=application.job.id)

@login_required
def logout(request):
    return redirect("home")



