import rest_framework_filters as filters

from .models import AutoPart


class AutoPartFilter(filters.FilterSet):
    class Meta:
        model = AutoPart
        fields = {
            "name": ["iexact", "istartswith"],
            "description": ["icontains"],
            "price": ['lte', 'gte'],
            "quantity": ['lte', 'gte'],
        }
