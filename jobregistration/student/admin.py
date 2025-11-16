from django.contrib import admin
from .models import Student

# Optional: customize how Student appears in the admin
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'username',
        'gender',
        'technologies',
        'email',
        'mobile_number',
        'experience',
        'location',
    )
    search_fields = ('username', 'email', 'mobile_number')
    list_filter = ('gender', 'location', 'experience')

admin.site.register(Student, StudentAdmin)
