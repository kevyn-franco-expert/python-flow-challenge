from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Prefetch, Max
from django.utils import timezone
from datetime import timedelta
from .models import Customer, Interaction
from .filters import CustomerFilter


def login_view(request):
    if request.user.is_authenticated:
        return redirect('customer_list')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('customer_list')
    else:
        form = AuthenticationForm()

    return render(request, 'crm/login.html', {'form': form})


@login_required
def customer_list(request):
    customers = Customer.objects.select_related(
        'company', 'sales_rep'
    ).prefetch_related(
        Prefetch(
            'interactions',
            queryset=Interaction.objects.order_by('-interaction_date')[:1]
        )
    )

    if not request.user.is_superuser:
        customers = customers.filter(sales_rep=request.user)

    customer_filter = CustomerFilter(request.GET, queryset=customers)
    filtered_customers = customer_filter.qs

    sort_by = request.GET.get('sort', 'last_name')
    if sort_by == 'name':
        filtered_customers = filtered_customers.order_by('last_name', 'first_name')
    elif sort_by == 'company':
        filtered_customers = filtered_customers.order_by('company__name')
    elif sort_by == 'birthday':
        filtered_customers = filtered_customers.order_by('birth_date')
    elif sort_by == 'last_interaction':
        filtered_customers = filtered_customers.annotate(
            latest_interaction=Max('interactions__interaction_date')
        ).order_by('-latest_interaction')

    customer_data = []
    now = timezone.now()

    for customer in filtered_customers:
        latest_interaction = customer.interactions.first()
        interaction_info = None

        if latest_interaction:
            time_diff = now - latest_interaction.interaction_date
            if time_diff < timedelta(hours=1):
                time_ago = f"{int(time_diff.total_seconds() / 60)} minutes ago"
            elif time_diff < timedelta(days=1):
                time_ago = f"{int(time_diff.total_seconds() / 3600)} hours ago"
            else:
                time_ago = f"{time_diff.days} day{'s' if time_diff.days > 1 else ''} ago"

            interaction_info = {
                'time_ago': time_ago,
                'type': latest_interaction.interaction_type
            }

        customer_data.append({
            'customer': customer,
            'interaction': interaction_info
        })

    context = {
        'filter': customer_filter,
        'customer_data': customer_data,
        'current_sort': sort_by,
    }

    return render(request, 'crm/customer_list.html', context)