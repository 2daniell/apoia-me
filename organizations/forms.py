from django import forms

from organizations.models import Organization


class OrganizationForm(forms.ModelForm):
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                "id": "email",
                "class": "w-full px-4 py-3 border border-gray-300 rounded-lg outline-none focus:border-purple-600 focus:ring-2 focus:ring-purple-100",
                "placeholder": "Seu email",
                "required": True,
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "id": "password",
                "class": "w-full px-4 py-3 border border-gray-300 rounded-lg outline-none focus:border-purple-600 focus:ring-2 focus:ring-purple-100",
                "placeholder": "Crie uma senha",
                "minlength": "8",
                "required": True,
            }
        )
    )

    class Meta:
        model = Organization
        fields = ["name"]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "id": "organization_name",
                    "class": "w-full px-4 py-3 border border-gray-300 rounded-lg outline-none focus:border-purple-600 focus:ring-2 focus:ring-purple-100",
                    "placeholder": "Nome da sua organização",
                    "required": True,
                }
            )
        }

        labels = {
            "name": "Nome da organização",
            "email": "Email",
            "password": "Senha",
        }

    def clean_password(self):
        password = self.cleaned_data["password"]

        if len(password) < 8:
            raise forms.ValidationError("A senha precisa ter pelo menos 8 digitos")

        return password

    def clean_name(self):
        name = self.cleaned_data["name"]

        if len(name) < 3:
            raise forms.ValidationError("O nome da organização é muito curto")

        return name
