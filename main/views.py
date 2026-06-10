from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import WasteRequest

def landing(request):
    return render(request, 'main/landing.html')

@login_required(login_url='login')
def user_dashboard(request):
    # if request.user.role != 'user':
    #     return redirect('collector_dashboard')
    
    user_requests = WasteRequest.objects.filter(user=request.user)
    
    context = {
        'user': request.user,
        'total_requests': user_requests.count(),
        'pending_requests': user_requests.filter(status='pending').count(),
        'completed_requests': user_requests.filter(status='completed').count(),
        'recent_requests': user_requests[:5],
    }
    return render(request, 'main/user_dashboard.html', context)

@login_required(login_url='login')
def submit_request(request):
    if request.user.role != 'user':
        messages.error(request, 'Only users can submit waste requests')
        return redirect('collector_dashboard')
    
    if request.method == 'POST':
        WasteRequest.objects.create(
            user=request.user,
            waste_type=request.POST.get('waste_type'),
            description=request.POST.get('description'),
            quantity=request.POST.get('quantity'),
            location=request.POST.get('location'),
            phone_number=request.POST.get('phone_number'),
            status='pending'
        )
        messages.success(request, 'Waste request submitted successfully!')
        return redirect('user_dashboard')
    
    return render(request, 'main/submit_request.html')

@login_required(login_url='login')
def collector_dashboard(request):
    # if request.user.role != 'collector':
    #     return redirect('user_dashboard')
    
    pending_requests = WasteRequest.objects.filter(status='pending')
    my_requests = WasteRequest.objects.filter(collector=request.user)
    
    context = {
        'user': request.user,
        'pending_requests': pending_requests,
        'my_requests': my_requests,
        'total_pending': pending_requests.count(),
        'total_completed': my_requests.filter(status='completed').count(),
    }
    return render(request, 'main/collector_dashboard.html')

@login_required(login_url='login')
def accept_request(request, request_id):
    if request.user.role != 'collector':
        return redirect('user_dashboard')
    
    waste_request = WasteRequest.objects.get(id=request_id)
    waste_request.collector = request.user
    waste_request.status = 'accepted'
    waste_request.save()
    
    messages.success(request, 'Request accepted successfully!')
    return redirect('collector_dashboard')

