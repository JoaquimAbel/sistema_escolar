from rest_framework import serializers
from .models import User, Aluno, Nota, Presenca, Propina, Aviso, Curso, Disciplina
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            role=validated_data['role']
        )
        user.set_password(validated_data['password'])  # bcrypt
        user.save()
        return user


class AlunoSerializer(serializers.ModelSerializer):
    #username = serializers.CharField(source='user.username', read_only=True)
    curso_nome = serializers.CharField(source='curso.nome', read_only=True)

    class Meta:
        model = Aluno
        fields = ['id', 'nome', 'curso', 'curso_nome']
    '''user = serializers.StringRelatedField()  
    class Meta:
        model = Aluno
        fields = '__all__'
'''

class NotaSerializer(serializers.ModelSerializer):
    aluno_nome = serializers.CharField(source='aluno.user.username', read_only=True)
    disciplina_nome = serializers.CharField(source='disciplina.nome', read_only=True)
    class Meta:
        model = Nota
        fields = ['id', 'aluno', 'aluno_nome', 'disciplina', 'disciplina_nome', 'valor']

class PresencaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Presenca
        fields = '__all__'


class PropinaSerializer(serializers.ModelSerializer):
    status=serializers.SerializerMethodField()
    class Meta:
        model = Propina
        fields = '__all__'
    def get_status(self, obj):
        return "Pago" if obj.pago else "Em dívida"


class AvisoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aviso
        fields = '__all__'

class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = '__all__'


class DisciplinaSerializer(serializers.ModelSerializer):
    curso_nome = serializers.CharField(source='curso.nome', read_only=True)

    class Meta:
        model = Disciplina
        fields = ['id','nome','curso','curso_nome','professor']


class CustomTokenSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)

        # 🔥 adicionar role no token
        data['role'] = self.user.role

        return data

class NotaEncarregadoSerializer(serializers.ModelSerializer):
    # adiciona o nome do aluno
    aluno_nome = serializers.CharField(source='aluno.nome', read_only=True)
    disciplina_nome = serializers.CharField(source='disciplina.nome', read_only=True)

    class Meta:
        model = Nota
        fields = ['id', 'aluno_nome', 'disciplina_nome', 'valor']

class AvisoEncarregadoSerializer(serializers.ModelSerializer):
    #aluno_nome = serializers.CharField(source='aluno.nome', read_only=True)
    professor_nome = serializers.CharField(source='professor.username', read_only=True)

    class Meta:
        model = Aviso
        fields = ['id', 'encarregado', 'professor_nome', 'mensagem', 'data']

class PropinaEncarregadoSerializer(serializers.ModelSerializer):
    mes = serializers.CharField(source='mes', read_only=True)  
    data_pagamento = serializers.DateTimeField(source='data_pagamento', read_only=True) 

    class Meta:
        model = Propina
        fields = ['id', 'mes', 'valor', 'data_pagamento', 'status']
        