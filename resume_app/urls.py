from django.urls import path
from . import views

urlpatterns = [
    # The home page, where the user will upload files.
    path('', views.home, name='home'),
    # The results page, which will display the analysis.
    path('results/<int:analysis_id>/', views.results, name='results'),
]
