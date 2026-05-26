from django.contrib import admin
from .models import UserProfile, ShopItem, Purchase, ScheduleEntry, HomeworkExam, Notice, Grade


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'player_name', 'balance', 'created_at')
    search_fields = ('user__username', 'player_name')
    readonly_fields = ('created_at',)


@admin.register(ShopItem)
class ShopItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'rarity', 'price', 'is_active')
    list_filter = ('category', 'rarity', 'is_active')
    search_fields = ('name', 'item_id')
    list_editable = ('price', 'is_active')


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ('user', 'item', 'price_paid', 'is_equipped', 'purchased_at')
    list_filter = ('is_equipped',)
    search_fields = ('user__username', 'item__name')


@admin.register(ScheduleEntry)
class ScheduleEntryAdmin(admin.ModelAdmin):
    list_display = ('day', 'lesson_num', 'title', 'room', 'time_start', 'time_end', 'is_active')
    list_filter = ('day', 'is_active')
    list_editable = ('is_active',)


@admin.register(HomeworkExam)
class HomeworkExamAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'task_type', 'deadline', 'urgency', 'is_active')
    list_filter = ('task_type', 'urgency', 'is_active')
    list_editable = ('is_active',)


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_label', 'is_urgent', 'is_new', 'is_active', 'created_at')
    list_editable = ('is_urgent', 'is_new', 'is_active')


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'value', 'grade_type', 'date', 'comment')
    list_filter = ('value', 'subject')
    search_fields = ('user__username', 'subject')
    list_editable = ('value',)
