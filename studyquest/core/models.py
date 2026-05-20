from django.db import models
import json


class PlayerState(models.Model):
    session_key = models.CharField(max_length=40, unique=True, db_index=True)
    username = models.CharField(max_length=50, default='Scholar')
    xp = models.IntegerField(default=0)
    level = models.IntegerField(default=1)
    streak = models.IntegerField(default=0)
    tasks_completed = models.IntegerField(default=0)
    last_visit = models.DateTimeField(null=True, blank=True)
    state_json = models.TextField(default='{}')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_state(self):
        try:
            return json.loads(self.state_json)
        except Exception:
            return {}

    def set_state(self, data):
        self.state_json = json.dumps(data)

    def __str__(self):
        return f"{self.username} (LVL {self.level}, {self.xp} XP)"

    class Meta:
        verbose_name = 'Player State'
        verbose_name_plural = 'Player States'
