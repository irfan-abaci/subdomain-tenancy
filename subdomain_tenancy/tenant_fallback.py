"""
When no Domain row matches the request host, django-tenants calls this view
(see DEFAULT_NOT_FOUND_TENANT_VIEW in settings).

Example: user opens http://unknown.localhost:8000/ — redirect to the public host
signup page instead of 404.
"""

from urllib.parse import urlencode

from django.conf import settings
from django.http import HttpResponseRedirect


def redirect_unknown_tenant_to_signup(request):
    full = request.get_host()
    host_only = full.split(":")[0]
    port = full.split(":", 1)[1] if ":" in full else ""
    port_suffix = f":{port}" if port else ""

    base_domain = getattr(settings, "TENANT_BASE_DOMAIN", "localhost")
    path = getattr(settings, "UNKNOWN_TENANT_SIGNUP_PATH", "/signup/")
    if not path.startswith("/"):
        path = "/" + path

    explicit = getattr(settings, "UNKNOWN_TENANT_SIGNUP_URL", "").strip()
    if explicit:
        target = explicit
    elif host_only == base_domain or host_only.endswith(f".{base_domain}"):
        target = f"{request.scheme}://{base_domain}{port_suffix}{path}"
    else:
        pub = getattr(settings, "PUBLIC_PORTAL_BASE_URL", "http://localhost:8000").rstrip("/")
        target = f"{pub}{path}"

    sep = "&" if "?" in target else "?"
    return HttpResponseRedirect(f"{target}{sep}{urlencode({'unregistered_host': host_only})}")
