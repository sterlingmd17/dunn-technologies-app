import logging
from smtplib import SMTPException

from django.shortcuts import redirect, render
from django.contrib import messages
from django.conf import settings
from django.core.mail import EmailMessage
from .forms import ContactForm
from .pricing import PRICING, monthly_estimate


logger = logging.getLogger(__name__)


def render_site(request, template, context=None):
    """Keep public rates consistent across the website."""
    return render(request, template, {"pricing": PRICING, **(context or {})})

# Service slug -> human label mapping used for pricing and contact prefill
SERVICE_LABELS = {
    'helpdesk': 'Helpdesk & Support',
    'security': 'Managed Security',
    'backup': 'Backup & Disaster Recovery',
    'networking': 'Networking & Infrastructure',
    'cloud': 'Cloud Services',
    'voip': 'VoIP & UC',
    'servers': 'Servers & On-prem',
}


def home(request):
    return render_site(request, "website/home.html")


def services(request):
    return render_site(request, "website/services.html")


def service_area(request):
    return render_site(request, "website/service_area.html")


def about(request):
    return render_site(request, "website/about.html")


def pricing(request):
    return render_site(request, "website/pricing.html", {
        "estimate_default": monthly_estimate(5),
        "onsite_example": PRICING["hourly"] + PRICING["travel_hourly"],
    })


def contact(request):
    # Support pre-filling from ?plan=...&services=a,b,c
    prefilled_plan = request.GET.get('plan') if request.method == 'GET' else None
    prefilled_services = request.GET.get('services') if request.method == 'GET' else None

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            subject_prefix = getattr(settings, "CONTACT_EMAIL_SUBJECT_PREFIX", "[Website Lead]")
            subject = f"{subject_prefix} {data['company'] or data['name']}"
            message = (
                f"Name: {data['name']}\n"
                f"Company: {data['company']}\n"
                f"Email: {data['email']}\n"
                f"Phone: {data['phone']}\n\n"
                f"Team size: {data.get('users') or 'Not specified'}\n\n"
                f"Message:\n{data['message']}\n\n"
                f"Plan: {data.get('plan')}\n"
                f"Selected services: {data.get('selected_services')}"
            )

            recipient = getattr(settings, "CONTACT_RECIPIENT_EMAIL", "your_email@dunntech.com")

            if not recipient or recipient == "your_email@dunntech.com":
                messages.error(
                    request,
                    "The contact form is temporarily unavailable. Please try again later.",
                )
                logger.error("Contact recipient has not been configured")
                return render_site(request, "website/contact.html", {"form": form})

            email = EmailMessage(
                subject=subject,
                body=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[recipient],
                reply_to=[data["email"]],
            )

            try:
                email.send(fail_silently=False)
            except (SMTPException, OSError, ValueError) as exc:
                logger.exception("Contact form email failed: %s", exc)
                messages.error(
                    request,
                    "Your message could not be sent right now. Your details are still below; please try again later.",
                )
                return render_site(request, "website/contact.html", {"form": form})

            messages.success(request, "Your message has been sent.")
            # Redirect so refreshing the confirmation cannot resend the email.
            return redirect("contact")
    else:
        initial = {}
        if prefilled_plan:
            initial['plan'] = prefilled_plan
        if prefilled_services:
            # map slugs to human labels where possible
            services = []
            for s in prefilled_services.split(','):
                services.append(SERVICE_LABELS.get(s, s.replace('-', ' ').title()))
            initial['selected_services'] = ', '.join(services)
        try:
            users = int(request.GET.get('users', ''))
        except (TypeError, ValueError):
            users = None
        if users is not None and 1 <= users <= 500:
            initial['users'] = users
        form = ContactForm(initial=initial)

    return render_site(request, "website/contact.html", {"form": form})
