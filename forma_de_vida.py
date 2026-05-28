"""Modelo sencillo de una forma de vida con ADN, gestión de datos e interacciones ambientales."""
from __future__ import annotations
import random
from typing import Dict, Any, List

class ADN:
    """Representa un ADN simple con genes como pares clave-valor."""

    def __init__(self, genes: Dict[str, Any] | None = None) -> None:
        self.genes = genes or {
            "fuerza": 5,
            "curacion": 3,
            "metabolismo": 4,
            "curiosidad": 5,
            "resistencia": 4,
        }
        self.codigo = self._generar_codigo()

    def _generar_codigo(self) -> List[str]:
        """Genera una secuencia básica de instrucciones a partir del ADN."""
        codigo = []
        if self.genes["metabolismo"] >= 4:
            codigo.append("metabolizar")
        if self.genes["fuerza"] >= 5:
            codigo.append("responder_peligro")
        if self.genes["curacion"] >= 3:
            codigo.append("autocurar")
        if self.genes["curiosidad"] >= 4:
            codigo.append("explorar_alimento")
        if self.genes["resistencia"] >= 4:
            codigo.append("reparar_errores")
        if len(codigo) < 3:
            codigo.append("metabolizar")
        if "reproducirse" not in codigo:
            codigo.append("reproducirse")
        return codigo

    def expresar(self) -> Dict[str, Any]:
        """Retorna los rasgos expresados por el ADN."""
        return dict(self.genes)

    def transcribir(self) -> "ARN":
        """Transcribe el ADN en ARN y devuelve la secuencia de instrucciones."""
        return ARN(self.codigo)

    def mutar(self, intensidad: float = 0.2) -> ADN:
        """Devuelve una copia del ADN con cambios aleatorios pequeños."""
        nuevos_genes = {}
        for nombre, valor in self.genes.items():
            delta = random.uniform(-intensidad, intensidad) * valor
            nuevos_genes[nombre] = max(1, int(valor + delta))
        nuevo_adn = ADN(nuevos_genes)
        nuevo_adn.codigo = nuevo_adn._generar_codigo()
        return nuevo_adn

    def __repr__(self) -> str:
        return f"ADN({self.genes}, codigo={self.codigo})"


class ARN:
    """Representa ARN transcrito a partir del ADN y su sistema de reparación."""

    def __init__(self, secuencia: List[str]) -> None:
        self.secuencia = list(secuencia)
        self.error_mask = [False] * len(self.secuencia)

    def mutar(self, tasa: float = 0.1) -> None:
        """Simula errores de copia en el ARN."""
        posibles = [
            "metabolizar",
            "responder_peligro",
            "autocurar",
            "explorar_alimento",
            "reparar_errores",
            "reproducirse",
        ]
        for indice in range(len(self.secuencia)):
            if random.random() < tasa:
                self.secuencia[indice] = random.choice(posibles)
                self.error_mask[indice] = True

    def reparar(self, adn: ADN) -> None:
        """Corrige errores comparando la secuencia ARN con el ADN original."""
        for i, codon in enumerate(self.secuencia):
            if self.error_mask[i] and codon not in adn.codigo:
                self.secuencia[i] = adn.codigo[i % len(adn.codigo)]
                self.error_mask[i] = False

    def traducir(self) -> List[str]:
        """Devuelve las instrucciones finales que la forma de vida ejecutará."""
        return list(self.secuencia)

    def __repr__(self) -> str:
        errores = sum(self.error_mask)
        return f"ARN(secuencia={self.secuencia}, errores={errores})"


class GestorDatos:
    """Gestiona el estado y la información interna de la forma de vida."""

    def __init__(self, adn: ADN) -> None:
        self.adn = adn
        self.energia = 20
        self.salud = 15
        self.edad = 0
        self.historial = []

    def registrar_estado(self, evento: str) -> None:
        estado = {
            "edad": self.edad,
            "energia": self.energia,
            "salud": self.salud,
            "evento": evento,
        }
        self.historial.append(estado)

    def actualizar(self, energia: int = 0, salud: int = 0) -> None:
        self.energia = max(0, self.energia + energia)
        self.salud = max(0, min(30, self.salud + salud))

    def esta_viva(self) -> bool:
        return self.energia > 0 and self.salud > 0

    def __repr__(self) -> str:
        return (
            f"GestorDatos(energia={self.energia}, salud={self.salud}, edad={self.edad})"
        )


class Entorno:
    """Representa el entorno con recursos y peligros básicos."""

    def __init__(self) -> None:
        self.recursos = 30
        self.peligro = 5
        self.informacion = {
            "luz": True,
            "agua": True,
            "alimento": True,
        }

    def actualizar(self) -> None:
        self.recursos = max(0, self.recursos - random.randint(0, 3))
        self.peligro = min(10, max(0, self.peligro + random.randint(-2, 2)))
        self.informacion["alimento"] = self.recursos > 5
        if random.random() < 0.3:
            self.informacion["agua"] = random.choice([True, False])
        if random.random() < 0.3:
            self.informacion["luz"] = random.choice([True, False])

    def proveer_alimento(self, cantidad: int) -> int:
        consumido = min(self.recursos, cantidad)
        self.recursos -= consumido
        return consumido

    def describir(self) -> str:
        return (
            f"Entorno(recursos={self.recursos}, peligro={self.peligro}, "
            f"alimento={self.informacion['alimento']})"
        )

    def agregar_recurso(self, cantidad: int) -> None:
        self.recursos += cantidad
        self.informacion["alimento"] = self.recursos > 5

    def ajustar_peligro(self, valor: int) -> None:
        self.peligro = min(10, max(0, self.peligro + valor))


class FormaDeVida:
    """Encapsula la lógica de la forma de vida y su interacción con el entorno."""

    def __init__(self, nombre: str, adn: ADN) -> None:
        self.nombre = nombre
        self.estado = GestorDatos(adn)

    def metabolizar(self) -> None:
        """Consume energía basal en cada ciclo según el metabolismo del ADN."""
        metabolismo = self.estado.adn.genes["metabolismo"]
        costo = max(1, int(metabolismo / 2))
        self.estado.actualizar(energia=-costo)
        self.estado.registrar_estado("metabolismo")

    def buscar_alimento(self, entorno: Entorno) -> None:
        """Interactúa con el entorno para obtener recursos."""
        if entorno.informacion["alimento"]:
            tomado = entorno.proveer_alimento(6)
            self.estado.actualizar(energia=tomado)
            self.estado.registrar_estado(f"comer {tomado}")
        else:
            self.estado.actualizar(energia=-2, salud=-1)
            self.estado.registrar_estado("buscar alimento fallido")

    def curar(self) -> None:
        """Se recupera usando su capacidad de curación genética."""
        curacion = self.estado.adn.genes["curacion"]
        self.estado.actualizar(salud=curacion)
        self.estado.registrar_estado("curar")

    def reaccionar_peligro(self, entorno: Entorno) -> None:
        """Reduce el daño por peligro según la fuerza genética."""
        influencia = self.estado.adn.genes["fuerza"]
        if entorno.peligro > 6:
            dano = max(0, entorno.peligro - influencia)
            self.estado.actualizar(salud=-dano)
            self.estado.registrar_estado(f"evitar peligro: -{dano}")
        else:
            self.estado.registrar_estado("seguro")

    def reproducirse(self) -> FormaDeVida | None:
        """Crea una nueva forma de vida si tiene energía suficiente."""
        if self.estado.energia >= 25 and self.estado.salud >= 20:
            hijo_adn = self.estado.adn.mutar(intensidad=0.15)
            self.estado.actualizar(energia=-10)
            self.estado.registrar_estado("reproducir")
            return FormaDeVida(f"Descendiente_de_{self.nombre}", hijo_adn)
        return None

    def reparar_genetico(self) -> None:
        """Repara anomalías en su propio ADN y restablece su código genético."""
        adn = self.estado.adn
        for nombre, valor in adn.genes.items():
            if valor < 1:
                adn.genes[nombre] = 1
            elif valor > 10:
                adn.genes[nombre] = 10

        adn.codigo = adn._generar_codigo()
        self.estado.registrar_estado("reparacion genetica")

    def activar_codigo_genetico(self, entorno: Entorno) -> FormaDeVida | None:
        arn = self.estado.adn.transcribir()
        tasa_error = max(0.05, 0.25 - self.estado.adn.genes["resistencia"] * 0.03)
        arn.mutar(tasa_error)
        if self.estado.adn.genes["resistencia"] >= 3:
            arn.reparar(self.estado.adn)

        acciones = arn.traducir()
        hijo = None

        for accion in acciones:
            if accion == "metabolizar":
                self.metabolizar()
            elif accion == "responder_peligro":
                self.reaccionar_peligro(entorno)
            elif accion == "autocurar":
                self.curar()
            elif accion == "explorar_alimento":
                self.buscar_alimento(entorno)
            elif accion == "reparar_errores":
                self.reparar_genetico()
            elif accion == "reproducirse":
                if hijo is None:
                    hijo = self.reproducirse()

        self.estado.registrar_estado(f"codigo genetico ejecutado {acciones}")
        return hijo

    def ciclo(self, entorno: Entorno) -> FormaDeVida | None:
        """Ejecuta un ciclo de vida siguiendo primero su código genético."""
        if not self.estado.esta_viva():
            self.estado.registrar_estado("muerto")
            return None

        self.estado.edad += 1
        self.estado.registrar_estado("inicio ciclo")
        return self.activar_codigo_genetico(entorno)

    def __repr__(self) -> str:
        adn = self.estado.adn.expresar()
        return (
            f"{self.nombre}: edad={self.estado.edad}, energia={self.estado.energia}, "
            f"salud={self.estado.salud}, ADN={adn}"
        )


def procesar_comando(comando: str, entorno: Entorno, organismo: FormaDeVida) -> bool:
    comando = comando.strip().lower()
    if comando == "":
        return True
    if comando in {"q", "salir", "exit"}:
        return False
    if comando == "status":
        print(organismo)
        print(entorno.describir())
        return True
    if comando.startswith("alimento"):
        partes = comando.split()
        cantidad = int(partes[1]) if len(partes) > 1 and partes[1].isdigit() else 5
        tomado = entorno.proveer_alimento(cantidad)
        organismo.estado.actualizar(energia=tomado)
        organismo.estado.registrar_estado(f"alimentado por comando {tomado}")
        print(f"Se suministraron {tomado} recursos a SPLIX.")
        return True
    if comando.startswith("curar"):
        partes = comando.split()
        puntos = int(partes[1]) if len(partes) > 1 and partes[1].isdigit() else 4
        organismo.estado.actualizar(salud=puntos)
        organismo.estado.registrar_estado(f"curado por comando {puntos}")
        print(f"SPLIX recuperó {puntos} puntos de salud.")
        return True
    if comando.startswith("recurso"):
        partes = comando.split()
        cantidad = int(partes[1]) if len(partes) > 1 and partes[1].isdigit() else 5
        entorno.agregar_recurso(cantidad)
        print(f"Se agregaron {cantidad} recursos al entorno.")
        return True
    if comando.startswith("peligro"):
        partes = comando.split()
        cambio = int(partes[1]) if len(partes) > 1 and partes[1].isdigit() else 2
        entorno.ajustar_peligro(-abs(cambio))
        print(f"El peligro disminuyó en {abs(cambio)}.")
        return True
    if comando == "genes":
        print("Genes actuales:")
        for nombre, valor in organismo.estado.adn.genes.items():
            print(f"- {nombre}: {valor}")
        return True
    if comando.startswith("gene") or comando.startswith("adn"):
        partes = comando.split()
        if len(partes) == 3 and partes[2].isdigit() and partes[1] in organismo.estado.adn.genes:
            organismo.estado.adn.genes[partes[1]] = max(1, int(partes[2]))
            organismo.estado.adn.codigo = organismo.estado.adn._generar_codigo()
            organismo.estado.registrar_estado(f"gen {partes[1]} ajustado a {partes[2]}")
            print(f"El gen {partes[1]} se actualizó a {partes[2]}.")
        else:
            print("Uso: gene <nombre> <valor>  o  adn <nombre> <valor>")
        return True
    if comando.startswith("estado"):
        partes = comando.split()
        if len(partes) == 4 and partes[1].isdigit() and partes[2].isdigit() and partes[3].isdigit():
            organismo.estado.energia = max(0, int(partes[1]))
            organismo.estado.salud = max(0, min(30, int(partes[2])))
            organismo.estado.edad = max(0, int(partes[3]))
            organismo.estado.registrar_estado("estado ajustado por comando")
            print("Estado interno actualizado.")
        else:
            print("Uso: estado <energia> <salud> <edad>")
        return True
    print("Comando desconocido. Usa 'status', 'alimento N', 'curar N', 'recurso N', 'peligro N', 'gene <nombre> <valor>', 'estado <energia> <salud> <edad>' o 'q' para salir.")
    return True


def vivir(entorno: Entorno, organismo: FormaDeVida) -> None:
    print("SPLIX despierta y comienza a vivir. Espera comandos o presiona Enter para continuar.")
    while organismo.estado.esta_viva():
        entorno.actualizar()
        print("\nEntorno actualizado automáticamente.")
        print(entorno.describir())
        print(organismo)

        comando = input("Comando (Enter para continuar, 'q' para salir): ")
        if not procesar_comando(comando, entorno, organismo):
            break

        descendiente = organismo.ciclo(entorno)
        if descendiente is not None:
            print(f"Ha nacido un descendiente: {descendiente.nombre}")
            organismo = descendiente

    if not organismo.estado.esta_viva():
        print("SPLIX ya no puede continuar. La forma de vida ha terminado.")


if __name__ == "__main__":
    entorno = Entorno()
    vida = FormaDeVida("SPLIX", ADN())
    vivir(entorno, vida)
