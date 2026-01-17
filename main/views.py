import datetime
from django.db.models import F
from django.db.models.functions import Abs
from django.shortcuts import render
from django.views import View

from .models import *

class HomeView(View):
    def get (self, request):
        return render(request, 'index.html')

class ClubsView(View):
    def get (self, request):
        clubs = Club.objects.all()

        country = request.GET.get('country')
        if country:
            clubs = clubs.filter(country__name=country)

        context = {
            'clubs': clubs,

        }
        return render(request, 'clubs.html', context)

class LatestTransfersView(View):
    def get (self, request):
        transfers = Transfers.objects.filter(season=Season.objects.last()).order_by('-price')
        context = {
            'transfers': transfers
        }
        return render(request, 'latest-transfers.html', context)

class PlayersView(View):
    def get (self, request):
        players = Player.objects.all()
        context = {
            'players': players,

        }
        return render(request, 'players.html', context)

class TryoutsView(View):
    def get (self, request):
        return render(request, 'tryouts.html')

class AboutUsView(View):
    def get (self, request):
        return render(request, 'about.html')

class StatsView(View):
    def get (self, request):
        return  render(request, 'stats.html')

class U_20_Players(View):
    def get (self, request):
        now = datetime.datetime.now()
        date = now - datetime.timedelta(weeks=1043)
        players = Player.objects.filter(birthdate__gte=date).order_by('-price')
        context = {
            'players': players,

        }
        return render(request, 'U-20-players.html', context)

class Top_Accurate_Predictions(View):
    def get(self, request):
        players = Transfers.objects.filter(
            price_tft__gt=0
        ).annotate(
            moa=Abs(
                (1 - F('price') / F('price_tft')) * 100
            )
        ).order_by('moa')[:150]

        return render(request, 'stats/150-accurate-predictions.html', {
            'players': players
        })


class Top_clubs_about_expendutire(View):
    def get (self, request):
        clubs = Club.objects.all()[:50]
        context = {
            'clubs': clubs
        }
        return render(request, 'stats/top-50-clubs-by-expenditure-in-2021.html', context)

class Transfers_Records(View):
    def get (self, request):
        transfers = Transfers.objects.order_by('-price')
        context = {
            'transfers': transfers
        }
        return render(request, 'stats/transfer-records.html', context)

class Top_Clubs_Income(View):
    def get (self, request):
        clubs = Club.objects.all()
        context = {
            'clubs': clubs
        }
        return render(request, 'stats/top-50-clubs-by-income-in-2021.html', context)