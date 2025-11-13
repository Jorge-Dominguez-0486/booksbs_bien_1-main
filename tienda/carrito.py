


class Carrito:
    def __init__(self, request):
        self.request = request
        self.session = request.session
        carrito = self.session.get("carrito")
        if not carrito:
            carrito = self.session["carrito"] = {}
        self.carrito = carrito

# tienda/carrito.py

class Carrito:
    def __init__(self, request):
        self.request = request
        self.session = request.session
        carrito = self.session.get("carrito")
        if not carrito:
            carrito = self.session["carrito"] = {}
        self.carrito = carrito

    def agregar(self, libro):
        # Si el libro NO está en el carrito, lo agregamos
        if str(libro.id) not in self.carrito:
            self.carrito[str(libro.id)] = {
                "producto_id": libro.id,
                "nombre": libro.titulo,
                "precio": float(libro.precio),
                # "cantidad": 1, # Ya no necesitamos la cantidad
                "imagen": libro.portada.url,
                "acumulado": float(libro.precio) # El acumulado es solo el precio
            }
        # Si el libro YA está en el carrito, no hacemos nada (no se duplican digitales)
        self.guardar()

    def guardar(self):
        self.session["carrito"] = self.carrito
        self.session.modified = True

    def eliminar(self, libro):
        id = str(libro.id)
        if id in self.carrito:
            del self.carrito[id]
            self.guardar()

    # REMUEVE ESTA FUNCIÓN COMPLETA (ya no la necesitamos)
    # def restar(self, libro):
    #    id = str(libro.id)
    #    if id in self.carrito:
    #        self.carrito[id]["cantidad"] -= 1
    #        self.carrito[id]["acumulado"] -= float(libro.precio)
    #        if self.carrito[id]["cantidad"] <= 0:
    #            self.eliminar(libro)
    #        self.guardar()

    def limpiar(self):
        self.session["carrito"] = {}
        self.session.modified = True
        
    def obtener_total_precio(self):
        total = 0
        for key, value in self.carrito.items():
            total += float(value["acumulado"])
        return total
        
    def obtener_total_precio(self):
        total = 0
        for key, value in self.carrito.items():
            total += float(value["acumulado"])
        return total
    
