from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Startup Pages
    path('startups/', views.startup_list, name='startup_list'),
    path('startups/<int:id>/', views.startup_detail, name='startup_detail'),

    # Explore + Compare
    path('explore/', views.explore, name='explore'),
    path('compare/', views.compare, name='compare'),

    # JSON API Filters
    path('domain/<str:domain_id>/', views.filter_by_domain, name='filter_by_domain'),
    path('city/<str:city_id>/', views.filter_by_city, name='filter_by_city'),

    # Full API
    path('api/startups/', views.api_startups, name='api_startups'),
]

