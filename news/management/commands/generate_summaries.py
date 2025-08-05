from django.core.management.base import BaseCommand
from news.models import Article
from news.utils import generate_summary
from bs4 import BeautifulSoup
import requests


class Command(BaseCommand):
    help = 'Generate summaries for articles with empty summary using their source_url'

    def handle(self, *args, **options):
        count = 0

        articles = Article.objects.filter(summary__isnull=True) | Article.objects.filter(summary__exact='')

        for article in articles:
            if not article.source_url:
                continue

            try:
                # Fetch HTML from source
                response = requests.get(article.source_url, timeout=10)
                soup = BeautifulSoup(response.text, 'html.parser')

                # Extract all paragraph text
                paragraphs = soup.find_all('p')
                full_text = ' '.join([p.get_text() for p in paragraphs if len(p.get_text()) > 500])

                if len(full_text.split('.')) < 10:
                    continue  # Skip very short articles

                summary = generate_summary(full_text, num_sentences=6)

                if summary:
                    article.summary = summary
                    article.save()
                    count += 1

            except Exception as e:
                self.stdout.write(self.style.WARNING(f"Failed for {article.title}: {e}"))

        self.stdout.write(self.style.SUCCESS(f"Summaries generated for {count} articles."))
