from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone']

    # Optional custom validation
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if len(str(phone)) != 10:
            raise forms.ValidationError("Phone number must be 10 digits")
        return phone
