# backend/backend/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from cafeteria.views import (
    CafeteriaViewSet,
    CategoriaViewSet,
    ProductoViewSet,
    UsuarioViewSet,
    RolViewSet,
    PedidoViewSet,
    DetallePedidoViewSet,
    PagoViewSet
)

router = DefaultRouter()
router.register(r'cafeterias', CafeteriaViewSet)
router.register(r'categorias', CategoriaViewSet)
router.register(r'productos', ProductoViewSet)
router.register(r'usuarios', UsuarioViewSet)
router.register(r'roles', RolViewSet)
router.register(r'pedidos', PedidoViewSet)
router.register(r'detalle-pedidos', DetallePedidoViewSet)
router.register(r'pagos', PagoViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]