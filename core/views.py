from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import (
    User, Aluno, Nota, Presenca,
    Propina, Aviso, Curso, Disciplina
)

from .serializers import (
    UserSerializer, CursoSerializer, DisciplinaSerializer,
    AlunoSerializer, NotaSerializer, PresencaSerializer,
    PropinaSerializer, AvisoSerializer, CustomTokenSerializer
)
from .serializers import NotaEncarregadoSerializer, AvisoEncarregadoSerializer
from rest_framework_simplejwt.views import TokenObtainPairView


# 🔐 TOKEN CUSTOM
class CustomTokenView(TokenObtainPairView):
    serializer_class = CustomTokenSerializer


# 👤 USERS
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        if request.user.role != 'admin':
            return Response({"error": "Apenas admin pode criar usuários"}, status=403)
        return super().create(request, *args, **kwargs)


# 👨‍🎓 ALUNOS
class AlunoViewSet(viewsets.ModelViewSet):
    queryset = Aluno.objects.all()
    serializer_class = AlunoSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        if request.user.role != 'admin':
            return Response({"error": "Apenas admin pode criar alunos"}, status=403)
        return super().create(request, *args, **kwargs)


# 📝 NOTAS
class NotaViewSet(viewsets.ModelViewSet):
    queryset = Nota.objects.all()
    serializer_class = NotaSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        if self.request.user.role != 'professor':
            raise PermissionError("Apenas professor pode lançar notas")
        # força o professor logado a ser o professor da nota
        serializer.save(professor=self.request.user)
        
        

    '''def create(self, request, *args, **kwargs):
        if request.user.role != 'professor':
            return Response({"error": "Apenas professor pode lançar notas"}, status=403)

        request.data['professor'] = request.user.id
        return super().create(request, *args, **kwargs)'''


# 📚 DISCIPLINAS
class DisciplinaViewSet(viewsets.ModelViewSet):
    serializer_class = DisciplinaSerializer
    queryset = Disciplina.objects.all()
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "professor":
            return Disciplina.objects.filter(professor=user)
        if user.role == "admin":
            return Disciplina.objects.all()
        return Disciplina.objects.none()

# 🏫 CURSOS
class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
    permission_classes = [IsAuthenticated]


# 💰 PROPINAS
class PropinaViewSet(viewsets.ModelViewSet):
    queryset = Propina.objects.all()
    serializer_class = PropinaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role == 'admin':
            return Propina.objects.all()

        if user.role == 'encarregado':
            return Propina.objects.filter(aluno__encarregado=user)

        return Propina.objects.none()


# 📢 AVISOS
class AvisoViewSet(viewsets.ModelViewSet):
    queryset = Aviso.objects.all()
    serializer_class = AvisoSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        if request.user.role != 'professor':
            return Response({"error": "Apenas professor pode enviar avisos"}, status=403)

        request.data['professor'] = request.user.id
        return super().create(request, *args, **kwargs)

class PresencaViewSet(viewsets.ModelViewSet): 
    queryset = Presenca.objects.all() 
    serializer_class = PresencaSerializer 
    permission_classes = [IsAuthenticated] 
    def create(self, request, *args, **kwargs): 
        if request.user.role != 'professor': 
            return Response({"error": "Apenas professor pode lançar presença"}, status=403) 
        return super().create(request, *args, **kwargs)


class NotaEncarregadoViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = NotaEncarregadoSerializer
    #serializer_class = NotaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role != 'encarregado':
            return Nota.objects.none()
        # retorna apenas notas dos alunos do encarregado
        return Nota.objects.filter(aluno__encarregado=user)
    
class AvisoEncarregadoViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = AvisoEncarregadoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role != 'encarregado':
            return Aviso.objects.none()
        # retorna apenas avisos dos filhos deste encarregado
        return Aviso.objects.filter(encarregado=user).order_by('-data')
    
class PropinaEncarregadoViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PropinaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role != 'encarregado':
            return Propina.objects.none()

        # só propinas dos filhos do encarregado
        return Propina.objects.filter(aluno__encarregado=user).order_by('-id')