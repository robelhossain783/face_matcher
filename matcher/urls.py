from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from matcher.view.matcher_view import PersonCreateAPIView, GetInfoView, MatchingView
from matcher.view.frontend_view import CheckMatcher, CreatePerson, Home, Result, ShowAdd

urlpatterns = [
    # app
    path('app/api/create/', PersonCreateAPIView.as_view(), name="create"),
    path('app/api/get-info/', GetInfoView.as_view(), name="get_info"),
    path('app/api/check-matching/', MatchingView.as_view(), name="check_matching"),

    # web
    path('home/', Home, name="home"),
    path('home/create/', CreatePerson, name="create_person"),
    path('home/matching/', CheckMatcher, name="matching"),
    path('home/show_add/', ShowAdd, name="show_add"),
    path('home/result/', Result, name="result"),
]
