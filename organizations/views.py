from django.http import HttpRequest
from django.shortcuts import redirect, render
from django.views import View

from organizations.forms import OrganizationForm
from organizations.service import create_organization


class OrganizationView(View):
    def post(self, request: HttpRequest):
        form = OrganizationForm(request.POST)
        if form.is_valid():
            try:
                name = form.cleaned_data["name"]
                password = form.cleaned_data["password"]
                email = form.cleaned_data["email"]

                create_organization(name, password, email)
                return redirect("/")

            except ValueError as error:
                form.add_error(None, str(error))

        return render(request, "pages/register.html", {"form": form})

    def get(self, request: HttpRequest):
        form = OrganizationForm()
        return render(request, "pages/register.html", {"form": form})
