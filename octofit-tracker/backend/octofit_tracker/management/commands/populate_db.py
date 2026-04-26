from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from octofit_tracker.models import Team, Activity, Workout, LeaderboardEntry

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        User = get_user_model()
        # Try to delete, but if error, continue
        try:
            User.objects.all().delete()
            Team.objects.all().delete()
            Activity.objects.all().delete()
            LeaderboardEntry.objects.all().delete()
            Workout.objects.all().delete()
        except:
            pass

        # Teams
        marvel = Team.objects.create(name='Marvel', description='Superhero team')
        dc = Team.objects.create(name='DC', description='Another superhero team')

        # Users
        ironman = User.objects.create_user(username='ironman', email='ironman@marvel.com', password='test123')
        spiderman = User.objects.create_user(username='spiderman', email='spiderman@marvel.com', password='test123')
        batman = User.objects.create_user(username='batman', email='batman@dc.com', password='test123')
        superman = User.objects.create_user(username='superman', email='superman@dc.com', password='test123')

        # Add users to teams
        marvel.members.add(ironman, spiderman)
        dc.members.add(batman, superman)

        # Activities
        Activity.objects.create(user=ironman, activity_type='Running', duration=30, distance=5.0)
        Activity.objects.create(user=spiderman, activity_type='Cycling', duration=45, distance=10.0)
        Activity.objects.create(user=batman, activity_type='Swimming', duration=60, distance=2.0)
        Activity.objects.create(user=superman, activity_type='Weightlifting', duration=90)

        # Workouts
        Workout.objects.create(user=ironman, name='Morning Run', description='A quick morning run')
        Workout.objects.create(user=spiderman, name='Bike Ride', description='Cycling workout')
        Workout.objects.create(user=batman, name='Swim Session', description='Swimming workout')
        Workout.objects.create(user=superman, name='Strength Training', description='Weightlifting session')

        # Leaderboard
        LeaderboardEntry.objects.create(user=ironman, points=100, rank=1)
        LeaderboardEntry.objects.create(user=spiderman, points=90, rank=2)
        LeaderboardEntry.objects.create(user=batman, points=80, rank=3)
        LeaderboardEntry.objects.create(user=superman, points=70, rank=4)

        self.stdout.write(self.style.SUCCESS('Successfully populated the database with test data'))
