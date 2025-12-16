from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Client, Project
from .forms import ClientForm, ProjectForm
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Campaign
from .forms import CampaignForm
from django.db.models import Sum
from django.contrib.auth.decorators import user_passes_test
from .ai_engine import campaign_insights
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth import login, logout
# Create your views here.


def home(request):
    return render(request, 'home.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)  # auto-login after registration
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def dashboard(request):
    total_clients = Client.objects.count()
    total_projects = Project.objects.count()

    campaign_data = Campaign.objects.aggregate(
        total_clicks=Sum('clicks'),
        total_conversions=Sum('conversions')
    )

    context = {
        'total_clients': total_clients,
        'total_projects': total_projects,
        'clicks': campaign_data['total_clicks'] or 0,
        'conversions': campaign_data['total_conversions'] or 0,
    }
    return render(request, 'dashboard.html', context)


# CLIENTS
@login_required
def client_list(request):
    clients = Client.objects.all()
    return render(request, 'clients/client_list.html', {'clients': clients})


@login_required
def client_create(request):
    form = ClientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('client_list')
    return render(request, 'clients/client_form.html', {'form': form, 'title': 'Add Client'})


@login_required
def client_update(request, pk):
    client = get_object_or_404(Client, pk=pk)
    form = ClientForm(request.POST or None, instance=client)
    if form.is_valid():
        form.save()
        return redirect('client_list')
    return render(request, 'clients/client_form.html', {'form': form, 'title': 'Edit Client'})


@login_required
def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        client.delete()
        return redirect('client_list')
    return render(request, 'clients/client_delete.html', {'client': client})


# PROJECTS
@login_required
def project_list(request):
    projects = Project.objects.select_related('client')
    return render(request, 'projects/project_list.html', {'projects': projects})


@login_required
def project_create(request):
    form = ProjectForm(request.POST or None)
    if form.is_valid():
        project = form.save(commit=False)
        project.created_by = request.user
        project.save()
        return redirect('project_list')
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Add Project'})


@login_required
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    form = ProjectForm(request.POST or None, instance=project)
    if form.is_valid():
        form.save()
        return redirect('project_list')
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Edit Project'})


@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        return redirect('project_list')
    return render(request, 'projects/project_delete.html', {'project': project})

# CAMPAIGNS
@login_required
def campaign_list(request):
    campaigns = Campaign.objects.all()

    insights_data = {}
    for campaign in campaigns:
        insights_data[campaign.id] = campaign_insights(campaign)

    return render(
        request,
        'campaigns/campaign_list.html',
        {
            'campaigns': campaigns,
            'insights_data': insights_data
        }
    )



@login_required
def campaign_create(request):
    form = CampaignForm(request.POST or None)
    if form.is_valid():
        campaign = form.save()
        send_campaign_alert(campaign)

        return redirect('campaign_list')
    return render(request, 'campaigns/campaign_form.html', {'form': form, 'title': 'Add Campaign'})


@login_required
def campaign_update(request, pk):
    campaign = get_object_or_404(Campaign, pk=pk)
    form = CampaignForm(request.POST or None, instance=campaign)
    if form.is_valid():
        form.save()
        return redirect('campaign_list')
    return render(request, 'campaigns/campaign_form.html', {'form': form, 'title': 'Edit Campaign'})


@login_required
def campaign_delete(request, pk):
    campaign = get_object_or_404(Campaign, pk=pk)
    if request.method == 'POST':
        campaign.delete()
        return redirect('campaign_list')
    return render(request, 'campaigns/campaign_delete.html', {'campaign': campaign})


def is_admin(user):
    return user.groups.filter(name='Admin').exists()

@login_required

def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        client.delete()
        return redirect('client_list')
    return render(request, 'clients/client_delete.html', {'client': client})


def send_campaign_alert(campaign):
    if campaign.conversions < 5:
        send_mail(
            subject="Campaign Performance Alert",
            message=f"The campaign {campaign.name} is underperforming.",
            from_email="alerts@basitech.com",
            recipient_list=["admin@basitech.com"],
        )
@login_required
def logout_user(request):
    logout(request)
    return redirect('home')
