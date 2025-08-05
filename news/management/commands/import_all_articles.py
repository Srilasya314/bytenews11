from django.core.management.base import BaseCommand
from news.utils import fetch_bbc_articles, fetch_cnn_articles, fetch_reuters_articles, clean_html, generate_summary
from news.models import Article, Category
from django.utils.timezone import now

class Command(BaseCommand):
    help = "Import and summarize news articles"

    def handle(self, *args, **kwargs):
        sources = [
            ("BBC", fetch_bbc_articles),
            ("CNN", fetch_cnn_articles),
            ("Reuters", fetch_reuters_articles),
        ]

        for source_name, fetch_func in sources:
            articles = fetch_func()
            category, _ = Category.objects.get_or_create(name=source_name)

            for data in articles:
                if not Article.objects.filter(title=data['title']).exists():
                    raw_content = clean_html(data['summary'])
                    summary = generate_summary(raw_content)

                    Article.objects.create(
                        title=data['title'],
                        content=raw_content,
                        summary=summary,
                        source_link=data['link'],
                        published_date=now(),
                        category=category
                    )

        self.stdout.write(self.style.SUCCESS("Articles imported with summaries."))
