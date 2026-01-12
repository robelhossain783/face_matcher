from django.contrib import admin
from matcher.models import Person


# Register your models here.
@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'age',
        'gender',
        'eye_color',
        'photo',
        'address',
        'created_at',
        'updated_at',
    )