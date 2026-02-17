from django.urls import path
from .views import (
    create_request,
    request_list,
    pending_request_list,
    approve_request,
    reject_request,
    complete_request,
)

urlpatterns = [
    path('create/', create_request, name='request-create'),
    path('all/', request_list, name='request-list'),
    path('pending/', pending_request_list, name='pending-request-list'),
    path('approve/<int:id>/', approve_request, name='approve-request'),
    path('reject/<int:id>/', reject_request, name='reject-request'),
    path('complete/<int:id>/', complete_request, name='complete-request'),
]
