from django.core.management.base import BaseCommand
from news.utils import fetch_bbc_articles
from news.models import Article, Category
from django.utils.timezone import now

class Command(BaseCommand):
    help = "Import REUTERS RSS articles"

    def handle(self, *args, **kwargs):
        articles = fetch_bbc_articles()
        category, _ = Category.objects.get_or_create(name="REUTERS")

        for data in articles:
            if not Article.objects.filter(title=data['title']).exists():
                Article.objects.create(
                    title=data['title'],
                    summary=data['summary'],
                    content=data['summary'],  # Using summary for now
                    source_link=data['link'],
                    published_date=now(),
                    category=category
                )
        self.stdout.write(self.style.SUCCESS("REUTERS Articles imported successfully"))
