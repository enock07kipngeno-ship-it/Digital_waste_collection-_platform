# steps
   #settings.py

    add this inside the TEMPLATES  ('BASE_DIR / 'templates')
   TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

--static & media config

STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / "static",
    "/var/www/static/",
]

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

- update 'urls.py'  (poject level)

  --from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),
    path('/', include('authentication.urls')),

]


  # step
  -creat the functions for login_user, logout user and register user and creat custom forms for them
  -creat models for userprofile
  -role will determine whether user is the (user or collector)

  ---=class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('collector', 'Collector'),
        ('user', 'User'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=32, choices=ROLE_CHOICES)

  --in the login_user' add a condition and direct to the respective dashboard

  def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)

        try:
             profile = UserProfile.objects.get(user=user)

        except UserProfile.DoesNotExist:
            messages.error(request, "Userprofile does not exist")
            return redirect('landing')
        
        if profile.role == 'collector':
            return redirect('collector_dashboard')
        elif profile.role == 'user':
            return redirect('user_dashboard')
        else:
            messages.error(request, "you don't have profile")

    else:
         messages.error(request, "oops something is went wrong")
         return render(request, 'authentication/login.html')
    
    return render(request, "authentication/login.html")

## dashboards
-design a dashboards for the collector and user
     (user_dhboard)
     (collector_dashboard)
 -users should have permission to make a request