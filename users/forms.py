from django import forms
from news.models import Category
from news.models import UserPreference

class PreferenceForm(forms.ModelForm):
    preferred_categories = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = UserPreference
        fields = ['preferred_categories']
