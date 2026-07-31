from monitor import monitor
from profesor import profesor
from profesor_asociado import profesor_asociado
juan=monitor("Juan Pardo","Matematicas",8)
julio=profesor("Julio Verne","Ciencia Ficcion")
jhon=profesor_asociado("Jhon P", "ADSO",25)
print(juan.remanente_estudios())
print(juan.datos_profesor())
print(julio.datos_profesor())
print(jhon.datos_profesor())
print(jhon.años_faltantes_retiro())