# Dunn Technologies

Django marketing website for business IT support in Portland, Oregon and Vancouver, Washington.

## Run locally

Use Python 3.12 or newer. Create a fresh environment if the existing saved environment points to a Python installation that has moved.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/. Test with `python manage.py test` and check configuration with `python manage.py check` from the active environment.

The settings read operating-system environment variables; they do not automatically load `.env` files. `.env.example` documents the SMTP variables. Configure the recipient and SMTP credentials in your deployment environment. For a local preview, use `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend` with a test recipient. Real email delivery needs a separate SMTP verification.

## Site structure

- Home: local photograph, four service groups, pricing entry point and contact.
- Services: managed support; networks and phones; security and recovery; cloud and infrastructure.
- Pricing: one monthly plan, a working estimate, additional-work rates, inclusions and FAQs.
- Our area: Portland, OR and Vancouver, WA coverage with scheduled onsite terms.
- About: practical support, tools selected for the business and clear costs.
- Contact: service/plan preselection, team size, accessible validation, and redirect after success.

Page URLs are retained. The shared layout is `website/templates/website/base.html`; the active stylesheet is `website/static/website/css/site.css`. Small progressive enhancements live in `website/static/website/js/site.js`. Navigation, content, FAQ disclosures and the contact form work without JavaScript. The owner's design preference is simple, concise and static: no entrance animations, scroll effects, smooth scrolling or moving hover effects. Keep JavaScript limited to useful controls such as the mobile menu and pricing estimate.

## Pricing decision — October 2, 2026

The owner's stated goal is a lower entry price for smaller teams. The refresh uses one clearly bounded plan instead of several overlapping packages:

| Service | Public rate | Scope |
| --- | --- | --- |
| Managed IT Essentials | $100/user/month; $300 monthly minimum | Business-hours remote support, primary workstation maintenance, patching, device health monitoring, routine account administration and vendor coordination |
| Onsite support | $150/hour; one-hour minimum | Hands-on work arranged in advance |
| Onsite travel | $75/hour of agreed round-trip travel time | Disclosed in the visit estimate |
| Projects | $150/hour or written fixed-scope proposal | Migrations, deployments, major changes |
| Licenses and specialist services | Quoted separately | Microsoft 365, security tooling, backup storage, servers, additional locations, complex infrastructure and after-hours arrangements |

All prices are USD, before applicable tax. Onboarding and remediation are scoped separately. Exact business hours, response targets, cancellation terms and additional charges belong in the written agreement. The working coverage assumption is business-hours support with third-party licenses billed separately; the owner has not supplied an underlying cost model or committed service hours.

The estimate is `max(users × 100, 300)`: 1–3 users are $300/month; 5 are $500; 10 are $1,000. A one-hour onsite visit plus one total hour of travel is $225 before tax and parts. `website/pricing.py` holds the rates; templates and the calculator read the same values.

### Regional evidence

These are providers' published offers reviewed October 2, 2026, not an independently measured market average. Scope varies, so these prices should not be treated as equivalent packages.

- [River Mountain Systems](https://www.rivermountainsystems.com/pricing.html), serving Vancouver/Portland: Essentials at $99/user/month with a 10-user minimum; higher $149 and $199 tiers; one-off hourly work at $175. This supports a near-$100 starting rate and shows how a lower account minimum can distinguish a small-team offer.
- [PDX Information Technology Services](https://pdxittech.com/faqs/): Gold starts at $100/user/month and Platinum is $180; its published Gold scope includes local onsite support and security tools. Dunn's offer has narrower inclusions and a smaller minimum, so the proposal must clearly itemize tools and visits.
- [Torres & Co. Technology](https://torrescotechnology.com/): small-business support starts at $150/hour. Retaining the existing $150 hourly rate is consistent with this published local example.
- [ClarionIT's Portland guide](https://clarionit.co/how-much-does-it-support-cost-small-business-portland/): describes $125–$175/hour and $80–$150/user/month depending on scope. These are that provider's estimates, not a market-wide survey.

### Margin discipline

The $300 minimum is a recommendation to cover account-level work, not proof of profitability. The owner wants to keep internal operating costs low, using open-source tools where practical. Client tools are selected for business needs, compatibility, budget and reliable support; paid products are appropriate when they fit better. Actual costs remain unmeasured: include hosting, storage, tool maintenance, support time and account administration even when software has no license fee. Compare collected monthly revenue with delivery costs; revisit the minimum or scope if the plan does not meet your target margin. Quote unsupported-system cleanup, infrastructure work and after-hours coverage separately. Add a security-inclusive tier only after tool costs, actual service time and coverage capacity are known.

## Static assets and deployment

The frontend uses local CSS, JavaScript, vector branding and the licensed Portland photo. It does not require Bootstrap, an icon-font CDN, a frontend build step or external font downloads. The service-area map loads lazily from Google.

```powershell
python manage.py collectstatic --noinput
```

`staticfiles/` is generated deployment output. Make changes in `website/static/`, then collect again. `website/static/website/img/CREDITS.txt` records the photograph's source and license. The original brand assets remain available alongside the cropped vector logo and favicon.

Before publishing, configure production hosts, the production secret, HTTPS and `DJANGO_DEBUG=False` in the deployment configuration. This refresh does not publish or change a live hosting environment.
