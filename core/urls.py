
from django.contrib import admin
from django.urls import path

from django.conf.urls.static import static
from django.conf import settings

from main.views import HomeView, ClubsView, LatestTransfersView, PlayersView, TryoutsView, AboutUsView, StatsView, \
    U_20_Players, Top_Accurate_Predictions, Top_clubs_about_expendutire, Transfers_Records, Top_Clubs_Income

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', HomeView.as_view(), name='home'),

    path('clubs/', ClubsView.as_view(), name='clubs'),

    path('latest-transfers/', LatestTransfersView.as_view(), name='latest-transfers'),

    path('players/', PlayersView.as_view(), name='players'),

    path('tryouts/', TryoutsView.as_view(), name='tryouts'),

    path('aboutus/', AboutUsView.as_view(), name='about'),

    path('stats/', StatsView.as_view(), name='stats'),

    path('U-20-players/', U_20_Players.as_view(), name='U-20-players'),

    path('top-150-accurate-predictions/', Top_Accurate_Predictions.as_view(), name='Top-Accurate-Predictions'),

    path('top-50-clubs-by-expenditure-in-2021/', Top_clubs_about_expendutire.as_view(), name='top-50-clubs-by-expenditure-in-2021'),

    path('transfers-records/', Transfers_Records.as_view(), name='transfers-records'),

    path('top-50-clubs-by-income-in-2021/', Top_Clubs_Income.as_view(), name='top-clubs-in-income')

]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
