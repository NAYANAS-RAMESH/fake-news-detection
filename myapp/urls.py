"""fake_news URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('login_get/',views.login_get),
    path('login_post/',views.login_post),
    path('article_views_get/<id>',views.article_views_get),
    path('article_views_post/',views.article_view_post),
    path('edit_staff_get/<id>',views.edit_staff_get),
    path('edit_staff_post/',views.edit_staff_post),
    path('Manage_addstaff_get/',views.Manage_addstaff_get),
    path('Manage_addstaff_post/',views.Manage_addstaff_post),
    path('send_reply_get/<id>',views.send_reply_get),
    path('send_reply_post/',views.send_reply_post),
    path('staff_view_get/',views.staff_view_get),
    path('staff_view_post/',views.staff_view_post),
    path('user_view_get/',views.user_view_get),
    path('user_view_post/',views.user_view_post),
    path('change_psw_get/',views.change_psw_get),
    path('change_psw_post/',views.change_psw_post),
    path('view_complaint_get/',views.view_complaint_get),
    path('view_complaint_post/',views.view_complaint_post),
    path('view_news_get/',views.view_news_get),
    path('view_news_post/',views.view_news_post),
    # path('add_article_get/<id>', views.add_article_get),
    # path('add_article_post/', views.add_article_post),
    path('add_articlestaff_get/<id>', views.add_articlestaff_get),
    path('add_articlestaff_post/', views.add_articlestaff_post),
    path('add_news_get/', views.add_news_get),
    path('add_news_post/', views.add_news_post),
    path('send_notification_get/', views.send_notification_get),
    path('send_notification_post/', views.send_notification_post),
    path('register_get/', views.register_get),
    path('register_post/', views.register_user_post),

    path('view_report_get/', views.view_report_get),
    path('view_report_post/', views.view_report_post),

    path('send_complaint_get/', views.send_complaint_get),
    path('send_complaint_post/', views.send_complaint_post),
    path('view_notification_get/', views.view_notification_get),
    path('view_notification_post/', views.view_notification_post),
    path('adminhome_get/', views.adminhome_get),
    path('staffhome_get/', views.staffhome_get),
    path('userhome_get/', views.userhome_get),
    path('delete_staff/<id>', views.delete_staff),
    path('Staffview_news_get/', views.Staffview_news_get),
    path('Staffview_news_post/', views.Staffview_news_post),
    path('edit_staffview_news_get/<id>', views.edit_staffview_news_get),
    path('edit_staffview_news_post/', views.edit_staffview_news_post),
    path('delete_staffview_news_get/<id>', views.delete_staffview_news_get),
    #path('article_views_user_get/', views.article_views_user_get),
    path('register_user_get/', views.register_user_get),
    path('register_user_post/', views.register_user_post),
    path('view_profile_user_get/', views.view_profile_user_get),
    path('edit_profile_user_get/', views.edit_profile_user_get),
    path('user_login_post/', views.user_login_post),
    path('user_change_psw_post/', views.user_change_psw_post),
    path('user_view_news_get/', views.user_view_news_get),
    path('user_view_notification_get/', views.user_view_notification_get),
    # path('user_view_notification_post/', views.user_view_notification_post),
    path('article_views_user_get/', views.article_views_user_get),
    # path('article_view_user_post/', views.article_view_user_post),
    path('report_views_user_get/', views.report_views_user_get),
    # path('report_view_user_post/', views.report_view_user_post),
    path('view_reply_user_get/', views.view_reply_user_get),
    path('send_feeback_post/', views.send_feeback_post),
    path('delete_feedback/', views.delete_feedback),
    path('Viewfeedback/', views.Viewfeedback),
    path('edit_profile_user_get/', views.edit_profile_user_get),
    path('view_profile_user_get/', views.view_profile_user_get),
    path('add_report_user_get/', views.add_report_user_get),
    path('home_get/', views.home_get),
    path('staff_get/', views.staff_get),
    path('article_views_staff_get/<id>', views.article_views_staff_get),
    path('delete_staffview_article_get/<id>', views.delete_staffview_article_get),
    path('send_news_post/', views.check_news_api),
    # path('send_news_post/', views.send_news_post),

    # path('detect/', views.detect_news),
    path('auto/', views.auto_scrape_detect),


    # path('send_news_post/', views.send_news_post),
    path('edit_articlestaff_get/<id>', views.edit_articlestaff_get),
    path('edit_articlestaff_post/', views.edit_articlestaff_post),
    path('forgot_password/', views.forgot_password),
    path('view_report_get/', views.view_report_get),
    path('view_report_post/', views.view_report_post),
    path('change_psw_staff_get/', views.change_psw_staff_get),
    path('change_psw_staff_post/', views.change_psw_staff_post),
    path('Manage_addwork_get/', views.Manage_addwork_get),
    path('add_work_post/', views.add_work_post),
    path('work_view_get/', views.work_view_get),
    path('view_work_post/', views.view_work_post),
    path('delete_work/<id>', views.delete_work),
    path('assign_work/<id>', views.assign_work),
    path('edit_work_get/<id>', views.edit_work_get),
    path('edit_work_post/', views.edit_work_post),
    path('assign_work_post/', views.assign_work_post),
    path('view_assign_work/', views.view_assign_work),
    path('staff_view_assign_work/', views.staff_view_assign_work),
    path('update_work_post/', views.update_work_post),
    path('update_work_status/<id>', views.update_work),
    path('view_profile/', views.view_profile),
    path('user_upload_post/', views.user_upload_post),
    path('user_view_post_get/', views.user_view_post_get),
    path('user_view_others_post_get/', views.user_view_others_post_get),
    path('delete_post/', views.delete_post),

    path('save_comment/', views.save_comment),
    path('view_comments/', views.view_comments),
    path('delete_comment/', views.delete_comment),
    path('get_comment_count/', views.get_comment_count),

]
