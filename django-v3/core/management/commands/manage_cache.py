"""
Django management command to manage API cache
Usage: 
    python manage.py manage_cache warm      # Warm cache with frequently accessed data
    python manage.py manage_cache clear     # Clear all cache
    python manage.py manage_cache stats     # Show cache statistics
"""

from django.core.management.base import BaseCommand
from django.core.cache import cache
from core.cache import CacheWarmer, CacheStats, CACHE_PREFIX, CACHE_VERSION


class Command(BaseCommand):
    help = "Manage API cache - warm, clear, or show stats"

    def add_arguments(self, parser):
        parser.add_argument(
            "action",
            type=str,
            choices=["warm", "clear", "stats"],
            help="Action to perform: warm (pre-cache data), clear (clear all cache), stats (show statistics)",
        )

    def handle(self, *args, **options):
        action = options["action"]

        if action == "warm":
            self.stdout.write(self.style.WARNING("Warming cache..."))
            results = CacheWarmer.warm_all()
            for result in results:
                self.stdout.write(self.style.SUCCESS(f"  [OK] {result}"))
            self.stdout.write(self.style.SUCCESS("\nCache warming completed!"))

        elif action == "clear":
            self.stdout.write(self.style.WARNING("Clearing all cache..."))
            cache.clear()
            self.stdout.write(self.style.SUCCESS("[OK] All cache cleared!"))

        elif action == "stats":
            self.stdout.write(self.style.WARNING("Cache Statistics:"))
            stats = CacheStats.get_stats()
            self.stdout.write(f"  Hits: {stats['hits']}")
            self.stdout.write(f"  Misses: {stats['misses']}")
            self.stdout.write(f"  Hit Rate: {stats['hit_rate']:.2%}")
            self.stdout.write(f"  Cache Version: {CACHE_VERSION}")
