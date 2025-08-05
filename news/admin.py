

# from django.contrib import admin
# from .models import Category, Article, UserPreference, ReadingHistory, SummaryFeedback  # ✅ all models at once

# # ✅ Put all imports first — this was the issue!
# class SummaryFeedbackInline(admin.TabularInline):
#     model = SummaryFeedback
#     extra = 0
#     readonly_fields = ('user', 'is_helpful', 'feedback_date')
#     can_delete = False

# @admin.register(Article)
# class ArticleAdmin(admin.ModelAdmin):
#     inlines = [SummaryFeedbackInline]
#     list_display = ['title', 'category', 'published_date', 'created_at', 'feedback_count']
#     list_filter = ['category', 'published_date']
#     search_fields = ['title', 'content']
#     readonly_fields = ['created_at']

#     def feedback_count(self, obj):
#         return obj.summaryfeedback_set.count()
#     feedback_count.short_description = 'Feedback'

# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ['name', 'description']
#     search_fields = ['name']

# @admin.register(UserPreference)
# class UserPreferenceAdmin(admin.ModelAdmin):
#     list_display = ['user']
#     filter_horizontal = ['preferred_categories']

# @admin.register(ReadingHistory)
# class ReadingHistoryAdmin(admin.ModelAdmin):
#     list_display = ['user', 'article', 'read_at']
#     list_filter = ['read_at']
from django.contrib import admin
from .models import Category, Article, UserPreference, ReadingHistory, SummaryFeedback
from .models import ArticleRating

@admin.register(ArticleRating)
class ArticleRatingAdmin(admin.ModelAdmin):
    list_display = ['user', 'article', 'rating', 'rated_at']
    list_filter = ['rating', 'rated_at']
    search_fields = ['user__username', 'article__title']


class SummaryFeedbackInline(admin.TabularInline):
    model = SummaryFeedback
    extra = 0
    readonly_fields = ('user', 'is_helpful', 'feedback_date')
    can_delete = False

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [SummaryFeedbackInline]
    list_display = ['title', 'category', 'published_date', 'created_at', 'feedback_count']
    list_filter = ['category', 'published_date']
    search_fields = ['title', 'content']
    readonly_fields = ['created_at']

    def feedback_count(self, obj):
        return obj.summaryfeedback_set.count()
    feedback_count.short_description = 'Feedback Count'

@admin.register(SummaryFeedback)
class SummaryFeedbackAdmin(admin.ModelAdmin):
    list_display = ['user', 'article', 'is_helpful', 'feedback_date']
    list_filter = ['is_helpful', 'feedback_date']
    search_fields = ['user__username', 'article__title']

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']

@admin.register(UserPreference)
class UserPreferenceAdmin(admin.ModelAdmin):
    list_display = ['user']
    filter_horizontal = ['preferred_categories']

@admin.register(ReadingHistory)
class ReadingHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'article', 'read_at']
    list_filter = ['read_at']
