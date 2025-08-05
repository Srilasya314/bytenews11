from django import forms
from .models import UserPreference, Category

class PreferenceForm(forms.ModelForm):
    preferred_categories = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Preferred Categories"
    )

    class Meta:
        model = UserPreference
        fields = ['preferred_categories']
