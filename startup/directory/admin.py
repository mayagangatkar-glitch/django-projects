from django.contrib import admin


from .models import Domain, City, Founder, Startup

admin.site.register(Domain)
admin.site.register(City)
admin.site.register(Founder)
admin.site.register(Startup)
