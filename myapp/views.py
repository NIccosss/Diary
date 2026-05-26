import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import (
    UserProfile, ShopItem, Purchase, ScheduleEntry,
    HomeworkExam, Notice, Grade, Subject, Attendance
)


def api_response(data=None, error=None, status=200):
    if error:
        return JsonResponse({'ok': False, 'error': error}, status=status)
    return JsonResponse({'ok': True, 'data': data or {}}, status=status)


@csrf_exempt
@require_http_methods(['POST'])
def api_register(request):
    body = json.loads(request.body)
    username = body.get('username', '').strip()
    password = body.get('password', '').strip()
    player_name = body.get('playerName', username).strip().upper()
    if not username or not password:
        return api_response(error='Логин и пароль обязательны', status=400)
    if len(password) < 4:
        return api_response(error='Пароль минимум 4 символа', status=400)
    if User.objects.filter(username__iexact=username).exists():
        return api_response(error='Пользователь уже существует', status=400)
    user = User.objects.create_user(username=username, password=password)
    UserProfile.objects.create(user=user, player_name=player_name)
    login(request, user)
    return api_response({'username': user.username, 'playerName': player_name})


@csrf_exempt
@require_http_methods(['POST'])
def api_login(request):
    body = json.loads(request.body)
    username = body.get('username', '').strip()
    password = body.get('password', '').strip()
    user = authenticate(request, username=username, password=password)
    if not user:
        return api_response(error='Неверный логин или пароль', status=401)
    login(request, user)
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return api_response({
        'username': user.username,
        'playerName': profile.player_name,
        'balance': profile.balance,
        'avatar': profile.get_avatar_config(),
        'settings': profile.get_settings(),
        'isAdmin': user.is_staff,
    })


@require_http_methods(['POST'])
def api_logout(request):
    logout(request)
    return api_response()


@login_required
def api_me(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    purchased_ids = list(Purchase.objects.filter(user=request.user).values_list('item__item_id', flat=True))
    equipped = list(Purchase.objects.filter(user=request.user, is_equipped=True).values_list('item__item_id', flat=True))
    return api_response({
        'username': request.user.username,
        'playerName': profile.player_name,
        'balance': profile.balance,
        'avatar': profile.get_avatar_config(),
        'settings': profile.get_settings(),
        'isAdmin': request.user.is_staff,
        'purchasedItems': purchased_ids,
        'equippedItems': equipped,
    })


@csrf_exempt
@login_required
@require_http_methods(['POST'])
def api_save_avatar(request):
    body = json.loads(request.body)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    profile.skin_color = body.get('skinColor', profile.skin_color)
    profile.hair_color = body.get('hairColor', profile.hair_color)
    profile.hair_style = body.get('hairStyle', profile.hair_style)
    profile.shirt_color = body.get('shirtColor', profile.shirt_color)
    profile.shirt_style = body.get('shirtStyle', profile.shirt_style)
    profile.pants_color = body.get('pantsColor', profile.pants_color)
    profile.pants_style = body.get('pantsStyle', profile.pants_style)
    profile.shoes_color = body.get('shoesColor', profile.shoes_color)
    profile.glasses = body.get('glasses', profile.glasses)
    profile.mask = body.get('mask', profile.mask)
    if body.get('playerName'):
        profile.player_name = body['playerName'].strip().upper()[:30]
    profile.save()
    return api_response({'avatar': profile.get_avatar_config()})


@csrf_exempt
@login_required
@require_http_methods(['POST'])
def api_save_settings(request):
    body = json.loads(request.body)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    profile.sound_enabled = body.get('sound', profile.sound_enabled)
    profile.animations_enabled = body.get('anim', profile.animations_enabled)
    profile.crt_enabled = body.get('crt', profile.crt_enabled)
    profile.city_enabled = body.get('city', profile.city_enabled)
    profile.notifications_enabled = body.get('notif', profile.notifications_enabled)
    profile.dark_mode = body.get('dark', profile.dark_mode)
    profile.save()
    return api_response({'settings': profile.get_settings()})


def api_shop_items(request):
    items = ShopItem.objects.filter(is_active=True)
    return api_response([item.to_dict() for item in items])


@csrf_exempt
@login_required
@require_http_methods(['POST'])
def api_buy_item(request):
    body = json.loads(request.body)
    item_id = body.get('itemId')
    item = get_object_or_404(ShopItem, item_id=item_id, is_active=True)
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if Purchase.objects.filter(user=request.user, item=item).exists():
        return api_response(error='Уже куплено', status=400)
    if profile.balance < item.price:
        return api_response(error='Недостаточно нейронов', status=400)
    profile.balance -= item.price
    profile.save()
    Purchase.objects.create(user=request.user, item=item, price_paid=item.price)
    return api_response({'balance': profile.balance, 'purchasedItemId': item_id})


@csrf_exempt
@login_required
@require_http_methods(['POST'])
def api_equip_item(request):
    body = json.loads(request.body)
    item_id = body.get('itemId')
    equip = body.get('equip', True)
    purchase = get_object_or_404(Purchase, user=request.user, item__item_id=item_id)
    purchase.is_equipped = equip
    purchase.save()
    item = purchase.item
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if equip and item.preview_var:
        field_map = {'--skin-color': 'skin_color', '--hair-color': 'hair_color', '--shirt-color': 'shirt_color', '--pants-color': 'pants_color', '--shoes-color': 'shoes_color'}
        db_field = field_map.get(item.preview_var)
        if db_field and item.preview_val:
            setattr(profile, db_field, item.preview_val)
    if equip and item.preview_hair:
        profile.hair_style = item.preview_hair
    if equip and item.preview_shirt:
        profile.shirt_style = item.preview_shirt
    if equip and item.preview_pants:
        profile.pants_style = item.preview_pants
    if equip and item.preview_overlay == 'glasses':
        profile.glasses = True
    if equip and item.preview_overlay == 'mask':
        profile.mask = True
    profile.save()
    return api_response({'avatar': profile.get_avatar_config()})


def api_schedule(request):
    day = request.GET.get('day', 'mon')
    entries = ScheduleEntry.objects.filter(day=day, is_active=True)
    return api_response([e.to_dict() for e in entries])


def api_homework(request):
    items = HomeworkExam.objects.filter(is_active=True)
    return api_response([i.to_dict() for i in items])


def api_notices(request):
    notices = Notice.objects.filter(is_active=True)
    return api_response([n.to_dict() for n in notices])


def api_subjects(request):
    subjects = Subject.objects.filter(is_active=True)
    return api_response([s.to_dict() for s in subjects])


@login_required
def api_journal(request):
    subject_filter = request.GET.get('subject')
    grades_qs = Grade.objects.filter(user=request.user)
    attend_qs = Attendance.objects.filter(user=request.user)
    if subject_filter:
        grades_qs = grades_qs.filter(subject=subject_filter)
        attend_qs = attend_qs.filter(subject=subject_filter)
    grades = [g.to_dict() for g in grades_qs]
    attendance = [a.to_dict() for a in attend_qs]
    return api_response({'grades': grades, 'attendance': attendance})


@login_required
def api_grades(request):
    grades = Grade.objects.filter(user=request.user)
    return api_response([g.to_dict() for g in grades])


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return api_response(error='Требуется авторизация', status=401)
        if not request.user.is_staff:
            return api_response(error='Нет прав', status=403)
        return view_func(request, *args, **kwargs)
    return wrapper


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_add_schedule(request):
    body = json.loads(request.body)
    entry = ScheduleEntry.objects.create(
        day=body.get('day', 'mon'),
        lesson_num=body.get('lessonNum', 1),
        time_start=body.get('timeStart', '09:00'),
        time_end=body.get('timeEnd', '09:40'),
        title=body.get('title', ''),
        room=body.get('room', ''),
        status=body.get('status', ''),
        order=body.get('order', 0),
    )
    return api_response(entry.to_dict())


@csrf_exempt
@admin_required
@require_http_methods(['POST', 'DELETE'])
def admin_schedule_item(request, pk):
    entry = get_object_or_404(ScheduleEntry, pk=pk)
    if request.method == 'DELETE':
        entry.is_active = False
        entry.save()
        return api_response()
    body = json.loads(request.body)
    for field in ['day', 'lesson_num', 'time_start', 'time_end', 'title', 'room', 'status']:
        key = ''.join(w.capitalize() if i else w for i, w in enumerate(field.split('_')))
        if key in body:
            setattr(entry, field, body[key])
    entry.save()
    return api_response(entry.to_dict())


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_add_homework(request):
    body = json.loads(request.body)
    from datetime import datetime
    deadline = datetime.strptime(body.get('deadline', '2026-03-01'), '%Y-%m-%d').date()
    item = HomeworkExam.objects.create(
        task_type=body.get('type', 'hw'),
        title=body.get('title', ''),
        subject=body.get('subject', ''),
        deadline=deadline,
        deadline_label=body.get('deadlineLabel', ''),
        urgency=body.get('urgency', 'normal'),
        description=body.get('description', ''),
    )
    return api_response(item.to_dict())


@csrf_exempt
@admin_required
@require_http_methods(['DELETE'])
def admin_homework_item(request, pk):
    item = get_object_or_404(HomeworkExam, pk=pk)
    item.is_active = False
    item.save()
    return api_response()


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_add_notice(request):
    body = json.loads(request.body)
    notice = Notice.objects.create(
        title=body.get('title', ''),
        body=body.get('body', ''),
        date_label=body.get('dateLabel', ''),
        is_urgent=body.get('isUrgent', False),
        is_new=body.get('isNew', True),
    )
    return api_response(notice.to_dict())


@csrf_exempt
@admin_required
@require_http_methods(['POST', 'DELETE'])
def admin_notice_item(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    if request.method == 'DELETE':
        notice.is_active = False
        notice.save()
        return api_response()
    body = json.loads(request.body)
    for field in ['title', 'body', 'date_label', 'is_urgent', 'is_new']:
        key = ''.join(w.capitalize() if i else w for i, w in enumerate(field.split('_')))
        if key in body:
            setattr(notice, field, body[key])
    notice.save()
    return api_response(notice.to_dict())


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_give_grade(request):
    body = json.loads(request.body)
    username = body.get('username', '')
    user = get_object_or_404(User, username__iexact=username)
    grade = Grade.objects.create(
        user=user,
        subject=body.get('subject', ''),
        value=int(body.get('value', 3)),
        grade_type=body.get('type', 'Оценка'),
        comment=body.get('comment', ''),
    )
    coins = grade.coin_reward()
    if coins != 0:
        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.balance = max(0, profile.balance + coins)
        profile.save()
    return api_response({**grade.to_dict(), 'coinsAwarded': coins})


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_add_attendance(request):
    body = json.loads(request.body)
    from datetime import datetime, date as today_date
    username = body.get('username', '')
    user = get_object_or_404(User, username__iexact=username)
    date_str = body.get('date', '')
    try:
        date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except (ValueError, TypeError):
        date = today_date.today()
    att, _ = Attendance.objects.update_or_create(
        user=user, subject=body.get('subject', ''), date=date,
        defaults={'status': body.get('status', 'present'), 'comment': body.get('comment', '')}
    )
    return api_response(att.to_dict())


@admin_required
def admin_list_users(request):
    users = User.objects.filter(is_active=True).select_related('profile')
    result = []
    for u in users:
        try:
            profile = u.profile
            result.append({'username': u.username, 'playerName': profile.player_name, 'balance': profile.balance, 'isAdmin': u.is_staff})
        except UserProfile.DoesNotExist:
            result.append({'username': u.username, 'playerName': u.username, 'balance': 0})
    return api_response(result)


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_add_shop_item(request):
    body = json.loads(request.body)
    item = ShopItem.objects.create(
        item_id=body.get('itemId', ''),
        name=body.get('name', ''),
        emoji=body.get('emoji', '🎁'),
        category=body.get('category', 'cosmetic'),
        rarity=body.get('rarity', 'common'),
        price=int(body.get('price', 10)),
        preview_var=body.get('previewVar') or None,
        preview_val=body.get('previewVal') or None,
        preview_hair=body.get('previewHair') or None,
        preview_shirt=body.get('previewShirt') or None,
        preview_pants=body.get('previewPants') or None,
        preview_overlay=body.get('previewOverlay') or None,
        preview_glow=body.get('previewGlow') or None,
    )
    return api_response(item.to_dict())


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_give_balance(request):
    body = json.loads(request.body)
    username = body.get('username', '')
    amount = int(body.get('amount', 0))
    user = get_object_or_404(User, username__iexact=username)
    profile, _ = UserProfile.objects.get_or_create(user=user)
    profile.balance += amount
    profile.save()
    return api_response({'balance': profile.balance})


@csrf_exempt
@admin_required
@require_http_methods(['POST'])
def admin_add_subject(request):
    body = json.loads(request.body)
    name = body.get('name', '').strip()
    if not name:
        return api_response(error='Название обязательно', status=400)
    subj, _ = Subject.objects.get_or_create(
        name=name,
        defaults={'emoji': body.get('emoji', '📚'), 'color': body.get('color', '#00e5ff'), 'order': body.get('order', 0)}
    )
    subj.is_active = True
    subj.save()
    return api_response(subj.to_dict())


@csrf_exempt
@admin_required
@require_http_methods(['DELETE'])
def admin_delete_subject(request, pk):
    subj = get_object_or_404(Subject, pk=pk)
    subj.is_active = False
    subj.save()
    return api_response()


def page_index(request):
    return render(request, 'myapp/index.html')


def page_login(request):
    return render(request, 'myapp/Mama.html')


def page_avatar(request):
    return render(request, 'myapp/avatar.html')


def page_shop(request):
    return render(request, 'myapp/shop.html')


def page_admin_panel(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        from django.http import HttpResponseRedirect
        return HttpResponseRedirect('/')
    return render(request, 'myapp/admin_panel.html')
