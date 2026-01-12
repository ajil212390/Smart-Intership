"""
Core Views - Template rendering for the Smart Internship System
These views serve the HTML templates for the Super Admin dashboard.
"""
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_http_methods


# ==================== Authentication Views ====================

def login_view(request):
    """Render the Super Admin login page and handle authentication."""
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Authenticate using email as username
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_full_name() or user.email}!')
            return redirect('core:dashboard')
        else:
            messages.error(request, 'Invalid email or password. Please try again.')
    
    return render(request, 'login.html')


def logout_view(request):
    """Log out the user and redirect to login page."""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('core:login')


# ==================== Dashboard Views ====================

@login_required
def dashboard_view(request):
    """Render the main Super Admin dashboard with overview stats."""
    context = {
        'total_institutions': 124,
        'total_coordinators': 450,
        'total_students': 12500,
        'active_internships': 890,
    }
    return render(request, 'dashboard.html', context)


# ==================== Institution Views ====================

@login_required
def manage_institutions_view(request):
    """Render the Manage Institutions page with list of all institutions."""
    context = {
        'page_title': 'Manage Institutions',
    }
    return render(request, 'manage_inst.html', context)


@login_required
def view_institution_view(request, institution_id=None):
    """Render the Institution Details page."""
    context = {
        'institution_id': institution_id,
        'page_title': 'Institution Details',
    }
    return render(request, 'view_inst.html', context)


@login_required
def institution_performance_view(request):
    """Render the Institutional Performance Report page."""
    context = {
        'page_title': 'Institutional Performance Statistics',
        'avg_placement_ratio': 78.5,
        'total_active_students': 12450,
        'avg_trainer_rating': 4.2,
        'internship_completion': 91.2,
    }
    return render(request, 'inst_per.html', context)


# ==================== Coordinator Views ====================

@login_required
def manage_coordinators_view(request):
    """Render the Manage Coordinators page."""
    context = {
        'page_title': 'Manage Coordinators',
        'total_coordinators': 128,
        'unassigned_coordinators': 12,
    }
    return render(request, 'manage_coor.html', context)


@login_required
def create_coordinator_view(request):
    """Render the Create Coordinator form page."""
    context = {
        'page_title': 'Create Coordinator Account',
    }
    return render(request, 'create_coor.html', context)


@login_required
def assign_coordinator_popup_view(request):
    """Render the Assign Coordinator modal/popup page."""
    context = {
        'page_title': 'Assign Coordinator to Institution',
    }
    return render(request, 'coordinat_pop.html', context)


# ==================== Student Views ====================

@login_required
def student_management_view(request):
    """Render the Global Student Management page."""
    context = {
        'page_title': 'Global Student Directory',
        'total_students': 12840,
        'active_interns': 4120,
        'placed_students': 3560,
    }
    return render(request, 'student_mang.html', context)


# ==================== Reports Views ====================

@login_required
def system_wide_reports_view(request):
    """Render the System-Wide Reports Dashboard."""
    context = {
        'page_title': 'System-Wide Reports Dashboard',
        'total_placements': 12450,
        'active_internships': 3200,
        'completion_rate': 88,
        'monthly_growth': 12.5,
    }
    return render(request, 'wide_rep.html', context)
