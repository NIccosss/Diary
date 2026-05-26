from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    # Character appearance
    skin_color = models.CharField(max_length=20, default='#ffffff')
    hair_color = models.CharField(max_length=20, default='#000000')
    hair_style = models.IntegerField(default=1)
    shirt_color = models.CharField(max_length=20, default='#000000')
    shirt_style = models.IntegerField(default=1)
    pants_color = models.CharField(max_length=20, default='#000000')
    pants_style = models.IntegerField(default=1)
    shoes_color = models.CharField(max_length=20, default='#222222')
    glasses = models.BooleanField(default=False)
    mask = models.BooleanField(default=False)
    player_name = models.CharField(max_length=30, default='PLAYER_01')
    balance = models.IntegerField(default=100)
    # Settings
    sound_enabled = models.BooleanField(default=True)
    animations_enabled = models.BooleanField(default=True)
    crt_enabled = models.BooleanField(default=True)
    city_enabled = models.BooleanField(default=True)
    notifications_enabled = models.BooleanField(default=False)
    dark_mode = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.player_name}"

    def get_avatar_config(self):
        return {
            'skinColor': self.skin_color,
            'hairColor': self.hair_color,
            'hairStyle': self.hair_style,
            'shirtColor': self.shirt_color,
            'shirtStyle': self.shirt_style,
            'pantsColor': self.pants_color,
            'pantsStyle': self.pants_style,
            'shoesColor': self.shoes_color,
            'glasses': self.glasses,
            'mask': self.mask,
            'playerName': self.player_name,
        }

    def get_settings(self):
        return {
            'sound': self.sound_enabled,
            'anim': self.animations_enabled,
            'crt': self.crt_enabled,
            'city': self.city_enabled,
            'notif': self.notifications_enabled,
            'dark': self.dark_mode,
        }


class ShopItem(models.Model):
    CATEGORY_CHOICES = [
        ('hair', 'Причёска'),
        ('shirt', 'Одежда верх'),
        ('pants', 'Одежда низ'),
        ('shoes', 'Обувь'),
        ('acc', 'Аксессуары'),
        ('pet', 'Питомцы'),
        ('effect', 'Эффекты'),
        ('boost', 'Буст'),
        ('cosmetic', 'Косметика'),
    ]
    RARITY_CHOICES = [
        ('common', 'Common'),
        ('rare', 'Rare'),
        ('epic', 'Epic'),
        ('legendary', 'Legendary'),
    ]
    item_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    emoji = models.CharField(max_length=10, default='🎁')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    rarity = models.CharField(max_length=20, choices=RARITY_CHOICES, default='common')
    price = models.IntegerField(default=10)
    # What this item changes on the avatar
    preview_var = models.CharField(max_length=50, blank=True, null=True)
    preview_val = models.CharField(max_length=50, blank=True, null=True)
    preview_hair = models.IntegerField(blank=True, null=True)
    preview_shirt = models.IntegerField(blank=True, null=True)
    preview_pants = models.IntegerField(blank=True, null=True)
    preview_overlay = models.CharField(max_length=50, blank=True, null=True)
    preview_glow = models.CharField(max_length=50, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.category}) - {self.price}₿"

    def to_dict(self):
        return {
            'id': self.item_id,
            'name': self.name,
            'emoji': self.emoji,
            'cat': self.category,
            'rarity': self.rarity,
            'price': self.price,
            'previewVar': self.preview_var,
            'previewVal': self.preview_val,
            'previewHair': self.preview_hair,
            'previewShirt': self.preview_shirt,
            'previewPants': self.preview_pants,
            'previewOverlay': self.preview_overlay,
            'previewGlow': self.preview_glow,
        }


class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='purchases')
    item = models.ForeignKey(ShopItem, on_delete=models.CASCADE)
    purchased_at = models.DateTimeField(auto_now_add=True)
    price_paid = models.IntegerField()
    is_equipped = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'item')

    def __str__(self):
        return f"{self.user.username} bought {self.item.name}"


class ScheduleEntry(models.Model):
    DAY_CHOICES = [
        ('mon', 'Понедельник'),
        ('tue', 'Вторник'),
        ('wed', 'Среда'),
        ('thu', 'Четверг'),
        ('fri', 'Пятница'),
        ('sat', 'Суббота'),
    ]
    day = models.CharField(max_length=3, choices=DAY_CHOICES, default='mon')
    lesson_num = models.IntegerField()
    time_start = models.CharField(max_length=10)
    time_end = models.CharField(max_length=10)
    title = models.CharField(max_length=150)
    room = models.CharField(max_length=50, blank=True)
    status = models.CharField(max_length=50, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['day', 'order', 'lesson_num']

    def __str__(self):
        return f"{self.get_day_display()} {self.lesson_num}. {self.title}"

    def to_dict(self):
        return {
            'id': self.pk,
            'day': self.day,
            'lessonNum': self.lesson_num,
            'timeStart': self.time_start,
            'timeEnd': self.time_end,
            'title': self.title,
            'room': self.room,
            'status': self.status,
        }


class HomeworkExam(models.Model):
    TYPE_CHOICES = [
        ('hw', 'Домашнее задание'),
        ('exam', 'Экзамен'),
        ('lab', 'Лабораторная'),
        ('test', 'Контрольная'),
    ]
    URGENCY_CHOICES = [
        ('urgent', 'Срочно'),
        ('soon', 'Скоро'),
        ('normal', 'Обычное'),
    ]
    task_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='hw')
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    deadline = models.DateField()
    deadline_label = models.CharField(max_length=50, blank=True)
    urgency = models.CharField(max_length=10, choices=URGENCY_CHOICES, default='normal')
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['deadline']

    def __str__(self):
        return f"{self.title} - {self.deadline}"

    def to_dict(self):
        return {
            'id': self.pk,
            'type': self.task_type,
            'title': self.title,
            'subject': self.subject,
            'deadline': self.deadline.strftime('%d.%m'),
            'deadlineLabel': self.deadline_label,
            'urgency': self.urgency,
            'description': self.description,
        }


class Notice(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    date_label = models.CharField(max_length=50)
    is_urgent = models.BooleanField(default=False)
    is_new = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def to_dict(self):
        return {
            'id': self.pk,
            'title': self.title,
            'body': self.body,
            'dateLabel': self.date_label,
            'isUrgent': self.is_urgent,
            'isNew': self.is_new,
        }


class Subject(models.Model):
    """Global subjects list — managed by admin in admin panel / Журнал."""
    name = models.CharField(max_length=150, unique=True)
    emoji = models.CharField(max_length=10, default='📚')
    color = models.CharField(max_length=20, default='#00e5ff')
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

    def to_dict(self):
        return {
            'id': self.pk,
            'name': self.name,
            'emoji': self.emoji,
            'color': self.color,
        }


class Grade(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='grades')
    subject = models.CharField(max_length=100)
    value = models.IntegerField()  # 1-5
    grade_type = models.CharField(max_length=50, default='Оценка')
    date = models.DateField(auto_now_add=True)
    comment = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.user.username} - {self.subject}: {self.value}"

    def to_dict(self):
        return {
            'id': self.pk,
            'subject': self.subject,
            'value': self.value,
            'type': self.grade_type,
            'date': self.date.strftime('%d.%m.%Y'),
            'comment': self.comment,
        }

    def coin_reward(self):
        """Coins rewarded/penalized for this grade."""
        return {5: 10, 4: 5, 3: 0, 2: -5}.get(self.value, 0)


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', 'Присутствовал'),
        ('absent', 'Отсутствовал'),
        ('excused', 'Уважительная причина'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='attendance')
    subject = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='present')
    comment = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['-date']
        unique_together = ('user', 'subject', 'date')

    def __str__(self):
        return f"{self.user.username} - {self.subject} {self.date}: {self.status}"

    def to_dict(self):
        return {
            'id': self.pk,
            'subject': self.subject,
            'date': self.date.strftime('%d.%m.%Y'),
            'status': self.status,
            'comment': self.comment,
        }
