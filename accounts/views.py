from django.http import HttpRequest
from django.shortcuts import render
from django.views import View


class AccountView(View):
    def get(self, request: HttpRequest):
        return render(request, "pages/login.html")
