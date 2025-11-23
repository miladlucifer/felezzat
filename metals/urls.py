from rest_framework import routers
from .views import MetalViewSet, LotViewSet, TransactionViewSet

router = routers.DefaultRouter()
router.register(r'metals', MetalViewSet, basename='metal')
router.register(r'lots', LotViewSet, basename='lot')
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = router.urls
