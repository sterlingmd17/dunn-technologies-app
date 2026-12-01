# Dunn Technologies project guide

This is a Django 6.0.2 brochure and lead-generation website for business IT support in Portland, Oregon and Vancouver, Washington. Python 3.12 or newer is required.

## Application structure

- `dunntechnologies/`: settings, WSGI/ASGI and root URL configuration.
- `website/views.py`: home, services, pricing, service_area, about and contact views; `render_site` supplies shared pricing context.
- `website/pricing.py`: public rates and the monthly-minimum calculation. Keep all website prices consistent with this source.
- `website/forms.py`: contact fields, autocomplete attributes, sanitization and team-size validation.
- `website/templates/website/`: pages extending `base.html`.
- `website/static/website/css/site.css`: the active design system.
- `website/static/website/js/site.js`: mobile navigation and the pricing estimate.
- `website/tests.py`: page, pricing, contact validation, email and preselection tests.
- `staticfiles/`: generated deployment output; refresh with `collectstatic` after static changes.

The frontend is local CSS and JavaScript without Bootstrap, external icon fonts, npm or a bundler. The map is a lazy Google embed. Content and navigation work without JavaScript, and FAQ disclosures use native `details`. On small screens, the contact form appears before the secondary information.

The owner wants a simple website with brief, direct copy and little visual motion. Do not add entrance animations, scroll effects, smooth scrolling or moving hover effects. Keep the local photograph and brand colors; use plain headings and short descriptions.

Tool selection follows the client's business needs, existing systems and budget. Open-source tools are an option for controlling internal operating costs. Paid products are equally appropriate when they fit the business better; agree on subscription costs in the proposal. Public copy should emphasize business fit, dependable support and clear costs.

## Routing and content

Preserve route names `home`, `services`, `pricing`, `service_area`, `about`, and `contact`. Use Django URL reversal and static tags in templates. The service-page groups are support, networks, protection and cloud. Use the existing four section IDs for fragment links.

The monthly plan covers business-hours remote support for agreed users and workstations. Onsite visits, projects, third-party licenses, specialist systems and after-hours arrangements are separate. Avoid unsupported claims about live 24/7 helpdesk, certifications, response guarantees, testimonials or bundled protection. Rates and scope are described in `README.md`.

## Contact flow

The contact view accepts `plan`, `services` and `users` query parameters for preselection. `ContactForm` validates and sanitizes submissions. Email uses environment-configured SMTP and recipient settings with the sender's email as reply-to. Failed sends preserve input and show a customer-facing message. Success redirects to the contact page so a refresh cannot resend the message. Templates show associated labels, a validation summary and field errors.

Use an in-memory or console email backend for local verification. Do not send test messages through a real recipient. Credentials stay in the deployment environment and outside source control. The settings do not automatically load `.env` files.

## Verification and deployment

```powershell
python -m pip install -r requirements.txt
python manage.py check
python manage.py test
python manage.py collectstatic --noinput
python manage.py runserver
```

The database is SQLite and contains Django's standard auth/admin/session schema. No custom business model migration is required for the website refresh. Read `README.md` for setup, public pricing rationale and the production configuration boundary.
