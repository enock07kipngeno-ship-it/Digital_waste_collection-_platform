from django.urls import path
from main.views import landing, user_dashboard, collector_dashboard

urlpatterns = [

    path('', landing, name='landing'),

    path('collector_dashboard/', collector_dashboard, name='collector_dashboard'), 
    path('dashboard/', user_dashboard, name='user_dashboard'),
    


]



    

