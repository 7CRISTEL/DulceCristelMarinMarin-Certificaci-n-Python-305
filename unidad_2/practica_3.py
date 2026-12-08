def crear_perfil(numero_control,**datos):
    return{"numero_control":numero_control, **datos}
perfil=crear_perfil(2540,nombre="Cris",semestre=3,carrera="programacion")
print(perfil["numero_control"],perfil["nombre"],perfil["semestre"], perfil["carrera"])
perfil=crear_perfil(3425,nombre="Daniel",semestre=3,carrera="programacion")
print(perfil["numero_control"],perfil["nombre"],perfil["semestre"], perfil["carrera"])
