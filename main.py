import random
from clases.jugador import Jugador
from clases.enemigo import Enemigo


def main():
    nombre_jugador = input("¡Bienvenido al juego! Por favor, ingresa tu nombre: ")
    jugador = Jugador(nombre_jugador)

    enemigos = [
        Enemigo("Alien", 50, 10),
        Enemigo("Robot", 30, 5),
        Enemigo("IA", 70, 15),
    ]

    enemigos_derrotados = []


    print("Comienza el juego")

    while enemigos:
        enemigo_actual = random.choice(enemigos)
        if enemigo_actual in enemigos_derrotados:
            continue

        print(f"Te encontraste con {enemigo_actual.nombre} en el camino")

        while enemigo_actual.salud > 0:
            accion = input("¿Que desea hacer? (atacar/huir):").lower()

            if accion == "atacar":
                danio_jugador = jugador.atacar()
                print(
                    f"Has atacado a {enemigo_actual.nombre} y le has causado {danio_jugador} puntos de daño"
                )
                enemigo_actual.recibir_danio(danio_jugador)

                if enemigo_actual.salud > 0:
                    danio_enemigo = enemigo_actual.atacar()
                    print(
                        f"El {enemigo_actual.nombre} te atacó y te causó {danio_enemigo} puntos de daño"
                    )
                    jugador.recibir_danio(danio_enemigo)

            elif accion == "huir":
                print("Has decidido huir del combate")
                break

        if jugador.salud <= 0:
            print("Has perdido la partida")
            break
        
        if enemigo_actual.salud <= 0:
            enemigos_derrotados.append(enemigo_actual)
            enemigos.remove(enemigo_actual)

        jugador.ganar_experiencia(20)

        continuar = input("¿Queres seguir explorando? (s/n): ").lower()

        if continuar != "s":
            print("¡Gracias por haber jugado!")
            break
    
    if not enemigos:
        print("¡Felicitaciones, has derrotado a todos los enemigos!")

if __name__ == "__main__": #__name__ al usarla nos asegura ejecutar el script solo desde el archivo/programa principal
    main()