import django_filters
from django.db.models import Q
from datetime import datetime, timedelta
from .models import Customer


class CustomerFilter(django_filters.FilterSet):
    search = django_filters.CharFilter(method='filter_search', label='Search')
    birthday_filter = django_filters.ChoiceFilter(
        method='filter_birthday',
        label='Birthday',
        choices=[
            ('today', 'Today'),
            ('this_week', 'This Week'),
            ('this_month', 'This Month'),
            ('next_week', 'Next Week'),
        ]
    )

    class Meta:
        model = Customer
        fields = ['search', 'birthday_filter', 'company', 'sales_rep']

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(first_name__icontains=value) |
            Q(last_name__icontains=value) |
            Q(company__name__icontains=value)
        )

    def filter_birthday(self, queryset, name, value):
        today = datetime.now().date()

        if value == 'today':
            return queryset.filter(
                birth_date__month=today.month,
                birth_date__day=today.day
            )
        elif value == 'this_week':
            week_end = today + timedelta(days=7)
            return queryset.filter(
                Q(birth_date__month=today.month, birth_date__day__gte=today.day) |
                Q(birth_date__month=week_end.month, birth_date__day__lte=week_end.day)
            )
        elif value == 'this_month':
            return queryset.filter(birth_date__month=today.month)
        elif value == 'next_week':
            next_week_start = today + timedelta(days=7)
            next_week_end = today + timedelta(days=14)
            return queryset.filter(
                Q(birth_date__month=next_week_start.month,
                  birth_date__day__gte=next_week_start.day) |
                Q(birth_date__month=next_week_end.month,
                  birth_date__day__lte=next_week_end.day)
            )

        return queryset