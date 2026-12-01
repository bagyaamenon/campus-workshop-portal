
from .models import Workshop
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, Workshop


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()

        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image']

    def clean_image(self):
        image = self.cleaned_data.get('image')

        if image:
            allowed = ['jpg', 'jpeg', 'png', 'webp']
            extension = image.name.rsplit('.', 1)[-1].lower()

            if extension not in allowed:
                raise forms.ValidationError(
                    "Only JPG, JPEG, PNG and WEBP are allowed."
                )

            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError(
                    "Image must be below 2 MB."
                )

        return image
    from .models import Workshop

class WorkshopForm(forms.ModelForm):
    class Meta:
        model = Workshop
        fields = [
            'title',
            'speaker_name',
            'session_date',
            'start_time',
            'end_time',
            'venue',
            'seat_limit',
            'description',
        ]

        widgets = {
            'session_date': forms.DateInput(attrs={'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
            'description': forms.Textarea(attrs={'rows': 4}),
        }
