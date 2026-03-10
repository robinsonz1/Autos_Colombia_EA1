from datetime import datetime, timedelta

class Usuario:
    def __init__(self, id_usuario, nombre, cedula, telefono):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

class Pago:
    def __init__(self, monto, usuario):
        self.monto = monto
        self.usuario = usuario
        self.fecha_pago = datetime.now()
        # Calculamos la vigencia de 30 días
        self.fecha_vencimiento = self.fecha_pago + timedelta(days=30)

    def verificar_vigencia(self):
        return datetime.now() < self.fecha_vencimiento

class Vehiculo:
    def __init__(self, placa, tipo, usuario):
        self.placa = placa
        self.tipo = tipo
        self.usuario = usuario # Relación con la clase Usuario

class SistemaParqueadero:
    def __init__(self):
        self.usuarios = {}
        self.pagos = {}
        self.registros = []

    def registrar_pago(self, cedula, monto):
        if cedula in self.usuarios:
            nuevo_pago = Pago(monto, self.usuarios[cedula])
            self.pagos[cedula] = nuevo_pago
            print(f"Pago registrado. Vence el: {nuevo_pago.fecha_vencimiento.date()}")
        else:
            print("Usuario no encontrado.")

    def validar_ingreso(self, placa, cedula):
        if cedula in self.pagos and self.pagos[cedula].verificar_vigencia():
            print(f"ACCESO CONCEDIDO para placa {placa}. Mensualidad al día.")
            return True
        else:
            print(f"ACCESO DENEGADO. Mensualidad vencida o no registrada.")
            return False

# --- PRUEBA DEL SISTEMA ---
if __name__ == "__main__":
    parqueadero = SistemaParqueadero()
    
    # 1. Registrar un usuario
    user1 = Usuario(1, "Juan Perez", "12345", "3001234567")
    parqueadero.usuarios["12345"] = user1
    
    # 2. Intentar ingresar sin pagar
    parqueadero.validar_ingreso("ABC-123", "12345")
    
    # 3. Registrar pago y volver a intentar
    parqueadero.registrar_pago("12345", 150000)
    parqueadero.validar_ingreso("ABC-123", "12345")