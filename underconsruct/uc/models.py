from django.db import models

# Create your models here.
from django.db import models
# from django.utils import timezone

class UnderConstruction(models.Model):
    is_under = models.BooleanField(default=False)
    uc_note = models.TextField(blank=True, null=True)
    uc_duration = models.DateTimeField(blank=True, null=True,help_text='note for under construction')
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="End date and time for under connstrution mode."
    )

    def __str__(self):
       # return f"UnderConstruction: {'Active' if self.is_under else 'Inactive'}"
       return f'Under costruction :{self.is_under}'