from rest_framework import serializers
from bson import ObjectId
from .models import User, Team, Activity, Workout, LeaderboardEntry

class ObjectIdField(serializers.Field):
    """Custom field to convert ObjectId to string and vice versa"""
    def to_representation(self, value):
        if isinstance(value, ObjectId):
            return str(value)
        return str(value)
    
    def to_internal_value(self, data):
        try:
            return ObjectId(data)
        except Exception:
            return data

class UserSerializer(serializers.ModelSerializer):
    id = ObjectIdField(read_only=True, source='_id')
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'bio', 'avatar']

class TeamSerializer(serializers.ModelSerializer):
    id = ObjectIdField(read_only=True, source='_id')
    members = UserSerializer(many=True, read_only=True)
    
    class Meta:
        model = Team
        fields = ['id', 'name', 'description', 'members']

class ActivitySerializer(serializers.ModelSerializer):
    id = ObjectIdField(read_only=True, source='_id')
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Activity
        fields = ['id', 'user', 'activity_type', 'duration', 'distance', 'date']

class WorkoutSerializer(serializers.ModelSerializer):
    id = ObjectIdField(read_only=True, source='_id')
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Workout
        fields = ['id', 'user', 'name', 'description', 'date']

class LeaderboardEntrySerializer(serializers.ModelSerializer):
    id = ObjectIdField(read_only=True, source='_id')
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = LeaderboardEntry
        fields = ['id', 'user', 'points', 'rank']
