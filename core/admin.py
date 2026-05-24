from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Aluno, Nota, Presenca, Propina, Aviso, Curso, Disciplina

# Registar User personalizado no admin
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Role", {"fields": ("role",)}),
    )

admin.site.register(User, CustomUserAdmin)

#restantes modelos
admin.site.register(Aluno)
admin.site.register(Nota)
admin.site.register(Presenca)
admin.site.register(Propina)
admin.site.register(Aviso)
admin.site.register(Curso)
admin.site.register(Disciplina)