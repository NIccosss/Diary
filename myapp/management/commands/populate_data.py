"""
Management command to populate initial data.
Usage: python manage.py populate_data
"""
from django.core.management.base import BaseCommand
from myapp.models import ShopItem, ScheduleEntry, HomeworkExam, Notice, Subject
from datetime import date


class Command(BaseCommand):
    help = 'Populate database with initial data'

    def handle(self, *args, **kwargs):
        self.populate_subjects()
        self.populate_shop()
        self.populate_schedule()
        self.populate_homework()
        self.populate_notices()
        self.stdout.write(self.style.SUCCESS('✅ Initial data created!'))

    def populate_subjects(self):
        subjects = [
            {'name': 'Программирование ИИ', 'emoji': '🤖', 'color': '#00e5ff', 'order': 1},
            {'name': 'История Ретро Игр', 'emoji': '🎮', 'color': '#ff00ea', 'order': 2},
            {'name': 'Нейросети и Матрица', 'emoji': '🧠', 'color': '#9d00ff', 'order': 3},
            {'name': 'Синтвейв-Эстетика', 'emoji': '🎵', 'color': '#ffea00', 'order': 4},
            {'name': 'Пиксель-Арт Воркшоп', 'emoji': '🖼', 'color': '#ff0055', 'order': 5},
            {'name': 'Математика', 'emoji': '➗', 'color': '#00e5ff', 'order': 6},
            {'name': 'Физика', 'emoji': '⚡', 'color': '#ff6b35', 'order': 7},
            {'name': 'Базы Данных', 'emoji': '💾', 'color': '#00ff88', 'order': 8},
        ]
        for data in subjects:
            Subject.objects.get_or_create(name=data['name'], defaults=data)
        self.stdout.write(f'  Created {len(subjects)} subjects')

    def populate_shop(self):
        items = [
            # ── HAIR ──
            {'item_id': 'hair_pink',    'name': 'Розовые волосы',     'emoji': '💇', 'category': 'hair',    'rarity': 'common',    'price': 15,  'preview_var': '--hair-color', 'preview_val': '#ff0055'},
            {'item_id': 'hair_cyan',    'name': 'Кибер-волосы',       'emoji': '💇', 'category': 'hair',    'rarity': 'rare',      'price': 25,  'preview_var': '--hair-color', 'preview_val': '#00e5ff'},
            {'item_id': 'hair_purple',  'name': 'Фиолет волосы',      'emoji': '💇', 'category': 'hair',    'rarity': 'rare',      'price': 25,  'preview_var': '--hair-color', 'preview_val': '#9d00ff'},
            {'item_id': 'hair_gold',    'name': 'Золотые волосы',     'emoji': '💇', 'category': 'hair',    'rarity': 'epic',      'price': 45,  'preview_var': '--hair-color', 'preview_val': '#ffea00'},
            {'item_id': 'hair_spike',   'name': 'Кибер-шипы',         'emoji': '⚡', 'category': 'hair',    'rarity': 'epic',      'price': 40,  'preview_hair': 3},
            {'item_id': 'hair_bow',     'name': 'Причёска с бантом',  'emoji': '🎀', 'category': 'hair',    'rarity': 'common',    'price': 20,  'preview_hair': 2},
            {'item_id': 'hair_under',   'name': 'Андеркат',           'emoji': '✂️', 'category': 'hair',    'rarity': 'rare',      'price': 30,  'preview_hair': 4},
            # ── SHIRTS (TOP) ──
            {'item_id': 'shirt_cyber',  'name': 'Кибер-куртка',       'emoji': '🧥', 'category': 'shirt',   'rarity': 'epic',      'price': 50,  'preview_shirt': 3},
            {'item_id': 'shirt_hoodie', 'name': 'Неон-Худи',          'emoji': '👕', 'category': 'shirt',   'rarity': 'rare',      'price': 35,  'preview_shirt': 4},
            {'item_id': 'shirt_tank',   'name': 'Киберпанк майка',    'emoji': '👕', 'category': 'shirt',   'rarity': 'common',    'price': 15,  'preview_shirt': 2},
            {'item_id': 'shirt_pink',   'name': 'Розовая рубашка',    'emoji': '👔', 'category': 'shirt',   'rarity': 'common',    'price': 15,  'preview_var': '--shirt-color', 'preview_val': '#ff0055'},
            {'item_id': 'shirt_cyan',   'name': 'Циановая рубашка',   'emoji': '👕', 'category': 'shirt',   'rarity': 'common',    'price': 15,  'preview_var': '--shirt-color', 'preview_val': '#00e5ff'},
            {'item_id': 'shirt_yellow', 'name': 'Жёлтая рубашка',    'emoji': '👕', 'category': 'shirt',   'rarity': 'common',    'price': 12,  'preview_var': '--shirt-color', 'preview_val': '#ffea00'},
            # ── PANTS (BOTTOM) ──
            {'item_id': 'pants_cargo',  'name': 'Карго штаны',        'emoji': '👖', 'category': 'pants',   'rarity': 'rare',      'price': 30,  'preview_pants': 3},
            {'item_id': 'pants_long',   'name': 'Длинные брюки',      'emoji': '👖', 'category': 'pants',   'rarity': 'common',    'price': 20,  'preview_pants': 2},
            {'item_id': 'pants_pink',   'name': 'Розовые шорты',      'emoji': '🩳', 'category': 'pants',   'rarity': 'common',    'price': 15,  'preview_var': '--pants-color', 'preview_val': '#ff0055'},
            {'item_id': 'pants_purple', 'name': 'Фиолетовые брюки',   'emoji': '👖', 'category': 'pants',   'rarity': 'rare',      'price': 25,  'preview_var': '--pants-color', 'preview_val': '#9d00ff'},
            # ── SHOES ──
            {'item_id': 'shoes_white',  'name': 'Белые кроссы',       'emoji': '👟', 'category': 'shoes',   'rarity': 'common',    'price': 20,  'preview_var': '--shoes-color', 'preview_val': '#ffffff'},
            {'item_id': 'shoes_gold',   'name': 'Золотые кроссы',     'emoji': '👟', 'category': 'shoes',   'rarity': 'legendary', 'price': 100, 'preview_var': '--shoes-color', 'preview_val': '#ffea00'},
            {'item_id': 'shoes_cyan',   'name': 'Кибер-обувь',        'emoji': '👟', 'category': 'shoes',   'rarity': 'rare',      'price': 40,  'preview_var': '--shoes-color', 'preview_val': '#00e5ff'},
            {'item_id': 'shoes_red',    'name': 'Красные кеды',       'emoji': '👟', 'category': 'shoes',   'rarity': 'common',    'price': 18,  'preview_var': '--shoes-color', 'preview_val': '#ff0055'},
            # ── ACCESSORIES (acc) ──
            {'item_id': 'acc_glasses',  'name': 'Кибер-очки',         'emoji': '🕶️', 'category': 'acc',     'rarity': 'rare',      'price': 45,  'preview_overlay': 'glasses'},
            {'item_id': 'acc_mask',     'name': 'Маска',              'emoji': '😷', 'category': 'acc',     'rarity': 'rare',      'price': 45,  'preview_overlay': 'mask'},
            # ── PETS ──
            {'item_id': 'pet_cat',      'name': 'Кибер-кот 🐱',       'emoji': '🐱', 'category': 'pet',     'rarity': 'epic',      'price': 60},
            {'item_id': 'pet_robot',    'name': 'Робот-дрон 🤖',      'emoji': '🤖', 'category': 'pet',     'rarity': 'legendary', 'price': 120},
            {'item_id': 'pet_fox',      'name': 'Пиксель-лис 🦊',     'emoji': '🦊', 'category': 'pet',     'rarity': 'epic',      'price': 80},
            {'item_id': 'pet_dragon',   'name': 'Неон-дракон 🐉',     'emoji': '🐉', 'category': 'pet',     'rarity': 'legendary', 'price': 150},
            # ── EFFECTS ──
            {'item_id': 'effect_glow',  'name': 'Неон-ауэра',         'emoji': '✨', 'category': 'effect',  'rarity': 'epic',      'price': 70,  'preview_glow': 'neon'},
            {'item_id': 'effect_fire',  'name': 'Огонь-трейл',        'emoji': '🔥', 'category': 'effect',  'rarity': 'legendary', 'price': 130, 'preview_glow': 'fire'},
            {'item_id': 'effect_cyber', 'name': 'Кибер-матрица',      'emoji': '💻', 'category': 'effect',  'rarity': 'rare',      'price': 55,  'preview_glow': 'matrix'},
            # ── BOOSTS ──
            {'item_id': 'boost_xp',     'name': 'Буст опыта x2',      'emoji': '⚡', 'category': 'boost',   'rarity': 'epic',      'price': 60},
            {'item_id': 'boost_coins',  'name': '+50 нейронов',        'emoji': '🧠', 'category': 'boost',   'rarity': 'common',    'price': 30},
            # ── COSMETIC ──
            {'item_id': 'skin_cyber',   'name': 'Кибер кожа',         'emoji': '🤖', 'category': 'cosmetic','rarity': 'legendary', 'price': 80,  'preview_var': '--skin-color', 'preview_val': '#00ffff'},
            {'item_id': 'skin_dark',    'name': 'Тёмная кожа',        'emoji': '🌑', 'category': 'cosmetic','rarity': 'common',    'price': 10,  'preview_var': '--skin-color', 'preview_val': '#5c3317'},
            {'item_id': 'skin_light',   'name': 'Светлая кожа',       'emoji': '🌕', 'category': 'cosmetic','rarity': 'common',    'price': 10,  'preview_var': '--skin-color', 'preview_val': '#fde8c8'},
        ]
        for data in items:
            ShopItem.objects.get_or_create(item_id=data['item_id'], defaults=data)
        self.stdout.write(f'  Created {len(items)} shop items')

    def populate_schedule(self):
        entries = [
            {'day': 'mon', 'lesson_num': 1, 'time_start': '09:20', 'time_end': '10:00', 'title': 'Программирование ИИ', 'room': 'CYBER-LAB', 'status': 'СКОРО', 'order': 1},
            {'day': 'mon', 'lesson_num': 2, 'time_start': '10:15', 'time_end': '10:55', 'title': 'История Ретро Игр', 'room': 'ROOM-80', 'order': 2},
            {'day': 'mon', 'lesson_num': 3, 'time_start': '11:10', 'time_end': '11:50', 'title': 'Нейросети и Матрица', 'room': 'NET-404', 'order': 3},
            {'day': 'mon', 'lesson_num': 4, 'time_start': '13:00', 'time_end': '13:40', 'title': 'Синтвейв-Эстетика', 'room': 'RETRO-01', 'order': 4},
            {'day': 'mon', 'lesson_num': 5, 'time_start': '13:55', 'time_end': '14:35', 'title': 'Пиксель-Арт Воркшоп', 'room': 'PIXEL-8', 'order': 5},
            {'day': 'tue', 'lesson_num': 1, 'time_start': '09:00', 'time_end': '09:40', 'title': 'Математика', 'room': 'MATH-01', 'order': 1},
            {'day': 'tue', 'lesson_num': 2, 'time_start': '09:55', 'time_end': '10:35', 'title': 'Физика', 'room': 'PHYS-02', 'order': 2},
            {'day': 'tue', 'lesson_num': 3, 'time_start': '11:00', 'time_end': '11:40', 'title': 'Программирование ИИ', 'room': 'CYBER-LAB', 'order': 3},
            {'day': 'wed', 'lesson_num': 1, 'time_start': '10:00', 'time_end': '10:40', 'title': 'Программирование ИИ', 'room': 'CYBER-LAB', 'order': 1},
            {'day': 'wed', 'lesson_num': 2, 'time_start': '11:00', 'time_end': '11:40', 'title': 'Базы Данных', 'room': 'DB-404', 'order': 2},
            {'day': 'wed', 'lesson_num': 3, 'time_start': '13:00', 'time_end': '13:40', 'title': 'Математика', 'room': 'MATH-01', 'order': 3},
            {'day': 'thu', 'lesson_num': 1, 'time_start': '09:00', 'time_end': '09:40', 'title': 'Нейросети и Матрица', 'room': 'NET-404', 'order': 1},
            {'day': 'thu', 'lesson_num': 2, 'time_start': '10:00', 'time_end': '10:40', 'title': 'Синтвейв-Эстетика', 'room': 'RETRO-01', 'order': 2},
            {'day': 'fri', 'lesson_num': 1, 'time_start': '09:00', 'time_end': '09:40', 'title': 'История Ретро Игр', 'room': 'ROOM-80', 'order': 1},
            {'day': 'fri', 'lesson_num': 2, 'time_start': '10:15', 'time_end': '10:55', 'title': 'Пиксель-Арт Воркшоп', 'room': 'PIXEL-8', 'order': 2},
            {'day': 'fri', 'lesson_num': 3, 'time_start': '11:10', 'time_end': '11:50', 'title': 'Физика', 'room': 'PHYS-02', 'order': 3},
        ]
        for data in entries:
            ScheduleEntry.objects.get_or_create(
                day=data['day'], lesson_num=data['lesson_num'], title=data['title'],
                defaults=data
            )
        self.stdout.write(f'  Created schedule entries')

    def populate_homework(self):
        tasks = [
            {'task_type': 'lab', 'title': 'Лаба №3: Neural Net', 'subject': 'Программирование ИИ', 'deadline': date(2026, 3, 15), 'deadline_label': 'СРОЧНО', 'urgency': 'urgent'},
            {'task_type': 'hw',  'title': 'Реферат: Pixel History', 'subject': 'История Ретро Игр', 'deadline': date(2026, 3, 20), 'deadline_label': '7 ДНЕЙ', 'urgency': 'soon'},
            {'task_type': 'exam','title': 'Экзамен: Нейросети', 'subject': 'Нейросети и Матрица', 'deadline': date(2026, 3, 30), 'deadline_label': '14 ДНЕЙ', 'urgency': 'normal'},
        ]
        for data in tasks:
            HomeworkExam.objects.get_or_create(title=data['title'], defaults=data)

    def populate_notices(self):
        notices_data = [
            {'title': '⚠ Изменение расписания', 'body': 'Пара по Нейросетям в пятницу перенесена с 11:10 на 14:00. Аудитория та же — NET-404.', 'date_label': '27 ФЕВРАЛЯ · СРОЧНО', 'is_urgent': True, 'is_new': True},
            {'title': 'PIXEL-ART КОНКУРС', 'body': 'Открыт прием работ на конкурс пиксельного искусства. Дедлайн — 15 марта. Призы: нейроны и звание CYBER_ARTIST.', 'date_label': '26 ФЕВРАЛЯ', 'is_urgent': False, 'is_new': True},
            {'title': 'Библиотека CYBER-LIB', 'body': 'Доступны новые материалы по synthwave-программированию. Раздел: NEON_DOCS v2.0.', 'date_label': '24 ФЕВРАЛЯ', 'is_urgent': False, 'is_new': False},
        ]
        for data in notices_data:
            Notice.objects.get_or_create(title=data['title'], defaults=data)
