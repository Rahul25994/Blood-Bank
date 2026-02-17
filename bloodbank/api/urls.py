from django.urls import path
from .views import api_pending_requests,api_update_status,donor_list

urlpatterns = [
    path('donors/', donor_list, name='donor-list'),
    path('staff/pending/', api_pending_requests),
    path('staff/update/<int:id>/', api_update_status),

]
