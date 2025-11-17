from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_http_methods

from .forms import ContactForm
from .models import Contact


def index(request):
    contacts = Contact.objects.all()
    form = ContactForm()
    return render(request, "app/index.html", {"contacts": contacts, "form": form})


@require_http_methods(["POST"])
def contact_create(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        contact = form.save()
        return JsonResponse({"contact": _serialize_contact(contact)})
    return JsonResponse({"errors": form.errors}, status=400)


@require_http_methods(["POST"])
def contact_update(request, pk: int):
    contact = get_object_or_404(Contact, pk=pk)
    form = ContactForm(request.POST, instance=contact)
    if form.is_valid():
        contact = form.save()
        return JsonResponse({"contact": _serialize_contact(contact)})
    return JsonResponse({"errors": form.errors}, status=400)


@require_http_methods(["POST"])
def contact_delete(request, pk: int):
    contact = get_object_or_404(Contact, pk=pk)
    contact.delete()
    return JsonResponse({"success": True})


def _serialize_contact(contact: Contact) -> dict:
    return {
        "id": contact.id,
        "full_name": contact.full_name,
        "phone_number": contact.phone_number,
        "email": contact.email,
        "notes": contact.notes,
        "created_at": contact.created_at.strftime("%d/%m/%Y %H:%M"),
    }
