class Lista: 

    def __init__(self, arrayElementos):
        self.arrayElementos = [] if arrayElementos is None else list(arrayElementos)

    def get_lista(self):
        return list(self.arrayElementos)    

    def sumarElementos(self, elemento:str) -> bool:
        if not elemento or elemento.strip() == "":
            return False
    
        self.arrayElementos.append(elemento)
        return True

    def eliminarElemento(self, indexElemento: int) -> bool:
        if indexElemento < 0 or indexElemento >= len(self.arrayElementos):
            return False
        self.arrayElementos.pop(indexElemento)
        return True
    
    def limpiarLista(self):
        self.arrayElementos = []