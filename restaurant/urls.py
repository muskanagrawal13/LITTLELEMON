from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'tables', views.BookingViewSet, basename='booking')

urlpatterns = [
    # Static HTML pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('reservations/', views.reservations, name='reservations'),

    # Menu API
    path('api/menu/', views.MenuItemsView.as_view(), name='menu-items'),
    path('api/menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='single-menu-item'),

    # Booking API
    path('api/', include(router.urls)),
]
