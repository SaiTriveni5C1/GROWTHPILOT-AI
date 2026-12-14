
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('leads/', views.lead_list, name='lead_list'),
    path('leads/add/', views.add_lead, name='add_lead'),
    path('leads/edit/<int:lead_id>/', views.edit_lead, name='edit_lead'),
    path('leads/delete/<int:lead_id>/', views.delete_lead, name='delete_lead'),   
path('followups/', views.followup_list, name='followup_list'),
path('followups/add/', views.add_followup, name='add_followup'),
path('followups/complete/<int:followup_id>/', views.complete_followup, name='complete_followup'),
path('followups/delete/<int:followup_id>/', views.delete_followup, name='delete_followup'),
path('analytics/', views.analytics_dashboard, name='analytics_dashboard'),
path(
    'content-assistant/',
    views.content_assistant,
    name='content_assistant'
),
path(
    'campaign-generator/',
    views.campaign_generator,
    name='campaign_generator'
),
path('intelligence-hub/', views.intelligence_hub, name='intelligence_hub'),
path('planner/', views.social_post_list, name='social_post_list'),
path('planner/add/', views.add_social_post, name='add_social_post'),
path('planner/delete/<int:post_id>/', views.delete_social_post, name='delete_social_post'),
path('planner/publish/<int:post_id>/', views.publish_social_post, name='publish_social_post'),
path('lead-scoring/', views.lead_scoring, name='lead_scoring'),
]
