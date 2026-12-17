from django.urls import path
from . import views


urlpatterns = [
    path('business/list/', views.BusineListView.as_view(), name='busine_list'),
    path('business/create/', views.BusineCreateView.as_view(), name='busine_create'),
    path('business/<int:pk>/detail/', views.BusineDetailView.as_view(), name='busine_detail'),
    path('business/<int:pk>/update/', views.BusineUpdateView.as_view(), name='busine_update'),
    path('business/<int:pk>/delete/', views.BusineDeleteView.as_view(), name='busine_delete'),

]
