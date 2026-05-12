from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home, name='home'),
    path('members/', views.member_list, name='member_list'),
    path('members/create/', views.member_create, name='member_create'),
    path('members/<int:pk>/', views.member_detail, name='member_detail'),
    path('cards/create/', views.card_create, name='card_create'),
    path('cards/create/<int:member_pk>/', views.card_create, name='card_create_for_member'),
    path('attendance/', views.attendance_create, name='attendance_create'),
    path('attendance/global/', views.global_attendance_create, name='global_attendance_create'),
    path('attendance/global/<int:culte_id>/edit/', views.global_attendance_edit, name='global_attendance_edit'),
    path('attendance/export/', views.attendance_export, name='attendance_export'),
    path('culte-sessions/create/', views.culte_session_create, name='culte_session_create'),
    path('culte-sessions/', views.culte_session_list, name='culte_session_list'),
    path('api/culte-sessions/', views.api_culte_sessions, name='api_culte_sessions'),
    path('alerts/', views.alerts_list, name='alerts_list'),
    path('alerts/export/', views.alerts_export, name='alerts_export'),
    path('alerts/<int:alert_id>/resolve/', views.alert_resolve, name='alert_resolve'),
    path('statistics/', views.statistics, name='statistics'),
    path('statistics/export/', views.statistics_export, name='statistics_export'),
    path('report/generate/', views.report_generate, name='report_generate'),
    path('report/export/pdf/', views.report_export_pdf, name='report_export_pdf'),
    path('report/export/docx/', views.report_export_docx, name='report_export_docx'),
    
    # Rapports MDEVISP
    path('mdevisp/', views.mdevisp_report, name='mdevisp_report'),
    path('mdevisp/annual/', views.mdevisp_annual_report, name='mdevisp_annual_report'),
    path('mdevisp/export/excel/', views.mdevisp_export_excel, name='mdevisp_export_excel'),
    path('mdevisp/export/word/', views.mdevisp_export_docx, name='mdevisp_export_docx'),

    
    # Gestion du Staff (Admin Local)
    path('staff/', views.staff_list, name='staff_list'),
    path('staff/add/', views.staff_add, name='staff_add'),
    path('staff/<int:user_id>/edit/', views.staff_edit, name='staff_edit'),

    # Dashboard Global (Pasteur Principal)
    path('dashboard/global/', views.global_dashboard, name='global_dashboard'),
    path('dashboard/global/church/add/', views.church_create_page, name='church_add'),
    path('dashboard/global/church/<int:church_id>/', views.church_detail_page, name='church_detail_global'),
    path('dashboard/global/church/<int:church_id>/edit/', views.church_edit_page, name='church_edit'),
    path('dashboard/global/church/<int:church_id>/delete/', views.church_delete, name='church_delete'),
    path('dashboard/global/church/<int:church_id>/user/add/', views.user_create_page, name='user_add_global'),
    path('dashboard/global/user/<int:user_id>/edit/', views.user_edit_page, name='user_edit_global'),
    path('dashboard/global/user/create/', views.user_account_create, name='user_account_create'),
    path('dashboard/global/export/<int:church_id>/', views.global_export_excel, name='global_export_excel'),
]
