from django import forms

from .models import LibraryRequest


class LibraryRequestForm(forms.ModelForm):
    class Meta:
        model = LibraryRequest
        fields = ["message"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 3}),
        }
