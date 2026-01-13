from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *


router = DefaultRouter()

router.register(r'users', UserViewSet)
router.register(r'friends', FriendViewSet)
router.register(r'establishment-types', EstablishmentTypeViewSet)
router.register(r'establishments', EstablishmentViewSet)
router.register(r'subscriptions', EstablishmentSubscriptionViewSet)
router.register(r'product-categories', ProductCategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'order-items', OrderItemViewSet)
router.register(r'deliveries', DeliveryViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('refresh/', RefreshTokenView.as_view()),
]
