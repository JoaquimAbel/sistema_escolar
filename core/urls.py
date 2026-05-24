from rest_framework import routers
from django.urls import path, include
from .views import UserViewSet, AlunoViewSet, CursoViewSet, NotaViewSet, PresencaViewSet, PropinaViewSet, AvisoViewSet, DisciplinaViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import CustomTokenView
from .views import NotaEncarregadoViewSet , AvisoEncarregadoViewSet, PropinaEncarregadoViewSet


router = routers.DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'alunos', AlunoViewSet)
router.register(r'notas-professor', NotaViewSet, basename='notas-professor')
router.register(r'presencas', PresencaViewSet)
router.register(r'propinas-admin', PropinaViewSet, basename='propinas-admin')
router.register(r'avisos-professor', AvisoViewSet, basename='avisos-professor')
router.register(r'disciplinas', DisciplinaViewSet)
router.register(r'cursos', CursoViewSet)

# Rotas encarregado
router.register(r'notas', NotaEncarregadoViewSet, basename='notas-encarregado')
router.register(r'avisos', AvisoEncarregadoViewSet, basename='avisos-encarregado')
router.register(r'propinas', PropinaEncarregadoViewSet, basename='propinas-encarregado')


urlpatterns = [
    path('', include(router.urls)),

    # JWT
    
    path('token/refresh/', TokenRefreshView.as_view()),
    path('token/', CustomTokenView.as_view()),
    
]

