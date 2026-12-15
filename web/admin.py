from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, WebCompany, WebPackage, WebJob, WebResume, WebApplication

# Register your models here.

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'phone', 'role', 'package', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Portal Info', {'fields': ('role', 'phone', 'package', 'package_purchased_at')}),
    )


admin.site.register(WebCompany)
admin.site.register(WebPackage)
admin.site.register(WebJob)
admin.site.register(WebResume)
admin.site.register(WebApplication)