from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Pages
    path('', views.page_login, name='login'),
    path('Mama.html', views.page_login, name='mama'),
    path('index.html', views.page_index, name='index'),
    path('avatar.html', views.page_avatar, name='avatar'),
    path('shop.html', views.page_shop, name='shop'),
    path('admin-panel/', views.page_admin_panel, name='admin_panel'),
    # Auth API
    path('api/register/', views.api_register, name='api_register'),
    path('api/login/', views.api_login, name='api_login'),
    path('api/logout/', views.api_logout, name='api_logout'),
    path('api/me/', views.api_me, name='api_me'),
    # Avatar & Settings
    path('api/avatar/save/', views.api_save_avatar, name='api_save_avatar'),
    path('api/settings/save/', views.api_save_settings, name='api_save_settings'),
    # Shop
    path('api/shop/items/', views.api_shop_items, name='api_shop_items'),
    path('api/shop/buy/', views.api_buy_item, name='api_buy_item'),
    path('api/shop/equip/', views.api_equip_item, name='api_equip_item'),
    # Content
    path('api/schedule/', views.api_schedule, name='api_schedule'),
    path('api/homework/', views.api_homework, name='api_homework'),
    path('api/notices/', views.api_notices, name='api_notices'),
    path('api/grades/', views.api_grades, name='api_grades'),
    # Journal
    path('api/subjects/', views.api_subjects, name='api_subjects'),
    path('api/journal/', views.api_journal, name='api_journal'),
    # Admin API
    path('api/admin/users/', views.admin_list_users, name='admin_list_users'),
    path('api/admin/schedule/add/', views.admin_add_schedule, name='admin_add_schedule'),
    path('api/admin/schedule/<int:pk>/', views.admin_schedule_item, name='admin_schedule_item'),
    path('api/admin/homework/add/', views.admin_add_homework, name='admin_add_homework'),
    path('api/admin/homework/<int:pk>/', views.admin_homework_item, name='admin_homework_item'),
    path('api/admin/notices/add/', views.admin_add_notice, name='admin_add_notice'),
    path('api/admin/notices/<int:pk>/', views.admin_notice_item, name='admin_notice_item'),
    path('api/admin/grade/give/', views.admin_give_grade, name='admin_give_grade'),
    path('api/admin/attendance/add/', views.admin_add_attendance, name='admin_add_attendance'),
    path('api/admin/shop/add/', views.admin_add_shop_item, name='admin_add_shop_item'),
    path('api/admin/balance/give/', views.admin_give_balance, name='admin_give_balance'),
    path('api/admin/subjects/add/', views.admin_add_subject, name='admin_add_subject'),
    path('api/admin/subjects/<int:pk>/', views.admin_delete_subject, name='admin_delete_subject'),
]
