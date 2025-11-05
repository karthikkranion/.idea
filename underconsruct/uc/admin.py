from django.contrib import admin
from .models import UnderConstruction
# Register your models here.
@admin.register(UnderConstruction)
class Underadmin(admin.ModelAdmin):
    list_display=['id','is_under','uc_duration', 'uc_note',]
    fields=['uc_note','uc_duration','is_under']