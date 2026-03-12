from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from directory.models import Startup, Domain, City
import json


# -----------------------------------------
# HOME PAGE
# -----------------------------------------
def home(request):
    return render(request, 'directory/home.html')


# -----------------------------------------
# STARTUP LIST PAGE
# -----------------------------------------
def startup_list(request):
    startups = Startup.objects.all()
    return render(request, 'directory/startup_list.html', {"startups": startups})


# -----------------------------------------
# STARTUP DETAIL PAGE
# -----------------------------------------
def startup_detail(request, id):
    startup = get_object_or_404(Startup, id=id)
    return render(request, "directory/startup_detail.html", {"startup": startup})


# -----------------------------------------
# EXPLORE PAGE (filters, chips, search)
# -----------------------------------------
def explore(request):
    startups = Startup.objects.all()
    domains = Domain.objects.all()
    cities = City.objects.all()

    startups_json = json.dumps([
        {
            "id": s.id,
            "name": s.name,
            "domain": s.domain.name,
            "city": s.location.name,
            "year": s.founded_year,
            "founders": s.founders_display(),
        }
        for s in startups
    ])

    return render(request, "directory/explore.html", {
        "startups": startups,
        "domains": domains,
        "cities": cities,
        "startups_json": startups_json
    })


# -----------------------------------------
# COMPARE PAGE (select 3 startups)
# -----------------------------------------
def compare(request):
    startups = Startup.objects.all()

    startups_json = json.dumps([
        {
            "id": s.id,
            "name": s.name,
            "domain": s.domain.name,
            "city": s.location.name,
            "year": s.founded_year,
            "founders": s.founders_display()
        }
        for s in startups
    ])

    return render(request, "directory/compare.html", {
        "startups": startups,
        "startups_json": startups_json
    })


# -----------------------------------------
# FILTER BY DOMAIN (JSON API)
# -----------------------------------------
def filter_by_domain(request, domain_id):
    domain = get_object_or_404(Domain, id=domain_id)
    startups = Startup.objects.filter(domain=domain)

    data = [{"id": s.id, "name": s.name} for s in startups]

    return JsonResponse({"domain": domain.name, "startups": data})


# -----------------------------------------
# FILTER BY CITY (JSON API)
# -----------------------------------------
def filter_by_city(request, city_id):
    city = get_object_or_404(City, id=city_id)
    startups = Startup.objects.filter(location=city)

    data = [{"id": s.id, "name": s.name} for s in startups]

    return JsonResponse({"city": city.name, "startups": data})


# -----------------------------------------
# FULL API LIST (JSON)
# -----------------------------------------
def api_startups(request):
    data = []

    for s in Startup.objects.all():
        data.append({
            "id": s.id,
            "name": s.name,
            "domain": s.domain.name,
            "location": s.location.name,
            "founders": s.founders_display(),
            "founded_year": s.founded_year,
            "description": s.description,
            "website": s.website,
        })

    return JsonResponse(data, safe=False)
