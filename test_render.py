import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test import RequestFactory
from django.template.loader import render_to_string
from django.contrib.auth.models import AnonymousUser
from django.contrib.messages.storage.fallback import FallbackStorage

req = RequestFactory().get('/')
req.user = AnonymousUser()
req.session = {}
setattr(req, '_messages', FallbackStorage(req))

try:
    print('Testing render of landing.html...')
    render_to_string('landing.html', request=req)
    print('SUCCESS: landing.html rendered')
except Exception as e:
    import traceback
    traceback.print_exc()
    print('FAILED:', type(e).__name__)
