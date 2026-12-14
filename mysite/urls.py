from django.contrib import admin
from django.urls import include, path

from polls import views

urlpatterns = [
    path("api/hello/", views.hello_api, name="hello_api"),
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
]
