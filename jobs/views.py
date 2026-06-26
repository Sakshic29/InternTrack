from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from .models import JobApplication
from .forms import JobApplicationForm

@login_required
def dashboard(request):
    apps = JobApplication.objects.filter(user=request.user)
    stats = apps.values('status').annotate(count=Count('status'))
    status_data = {s['status']: s['count'] for s in stats}
    context = {
        'total': apps.count(),
        'status_data': status_data,
        'recent': apps[:5],
    }
    return render(request, 'jobs/dashboard.html', context)

@login_required
def application_list(request):
    apps = JobApplication.objects.filter(user=request.user)
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    if query:
        apps = apps.filter(Q(company__icontains=query) | Q(role__icontains=query))
    if status:
        apps = apps.filter(status=status)
    return render(request, 'jobs/list.html', {'apps': apps, 'query': query, 'status': status})

@login_required
def add_application(request):
    form = JobApplicationForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.user = request.user
        obj.save()
        return redirect('list')
    return render(request, 'jobs/form.html', {'form': form, 'title': 'Add Application'})

@login_required
def edit_application(request, pk):
    app = get_object_or_404(JobApplication, pk=pk, user=request.user)
    form = JobApplicationForm(request.POST or None, request.FILES or None, instance=app)
    if form.is_valid():
        form.save()
        return redirect('list')
    return render(request, 'jobs/form.html', {'form': form, 'title': 'Edit Application'})

@login_required
def delete_application(request, pk):
    app = get_object_or_404(JobApplication, pk=pk, user=request.user)
    if request.method == 'POST':
        app.delete()
        return redirect('list')
    return render(request, 'jobs/confirm_delete.html', {'app': app})