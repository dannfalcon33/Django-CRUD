from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("contacts/create/", views.contact_create, name="contact_create"),
    path("contacts/<int:pk>/update/", views.contact_update, name="contact_update"),
    path("contacts/<int:pk>/delete/", views.contact_delete, name="contact_delete"),
]
