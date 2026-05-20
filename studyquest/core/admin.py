from django.contrib import admin
from .models import PlayerState


@admin.register(PlayerState)
class PlayerStateAdmin(admin.ModelAdmin):
    list_display = ('username', 'level', 'xp', 'streak', 'tasks_completed', 'updated_at')
    list_filter = ('level',)
    search_fields = ('username',)
    readonly_fields = ('session_key', 'created_at', 'updated_at')
    ordering = ('-xp',)
