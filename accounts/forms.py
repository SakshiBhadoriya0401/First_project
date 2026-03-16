from django import forms
from .models import User

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)     #So characters appear as ●●●●● instead of plain text.

    class Meta:
        model = User
        fields = ["user_type", "first_name", "last_name", "username", "email", "password"]


    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  # Hash password
        if commit:
            user.save()
        return user

class LoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))
    # forms.EmailField ensures the user enters a valid email address.
    # widget=forms.EmailInput(...) customizes the HTML input element.
    #class='form-control' → Bootstrap styling.
    #placeholder='Email' → shows “Email” as a hint inside the input box.

    def clean(self):
        cleaned_data = super().clean()   #Calls the parent clean() method to get the default cleaned and validated data.
        email = cleaned_data.get("email")
        password = cleaned_data.get("password")
        # Retrieves the values entered by the user for email and password from cleaned_data

        # Check credentials
        if email and password:
            try:
                user = User.objects.get(email=email)        #Looks for a user in the database with the entered email.
            except User.DoesNotExist:
                raise forms.ValidationError("Invalid email or password")

            if not user.check_password(password):
                raise forms.ValidationError("Invalid email or password")

            cleaned_data['user'] = user  # store user object for use in view
        return cleaned_data