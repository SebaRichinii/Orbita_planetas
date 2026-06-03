import pygame
import math

pygame.init()

WIDTH, HEIGHT = 900, 900
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simulador de orbita")

NEGRO = (0, 0, 0)
AMARILLO = (255, 255, 0)
MARRON =(150,75,0)
DORADO = (255,215,0)
AZUL = (100, 149, 237)
ROJO =(225,0,0)
MARRONCLARO=(152,118,84)
AMARILLOOSCURO=(186,142,35)
CELESTE=(178,255,255)
AZULOSCURO=(35,40,80)


class Planeta:      #posicion, radio, color, masa
    def __init__(self, x, y, radio, color, masa):
        self.x = x
        self.y = y
        self.radio = radio
        self.color = color
        self.masa = masa
        self.orbita = [] #lista vacía para guardar los puntos anteriores por los que paso el planeta 
        self.vel_x = 0 #arrancan de cero porque no se movieron, es su valor inicial 
        self.vel_y = 0


class Fisica:

    def atraccion(self, p1, p2):

        gravedad = 0.1   # aumentamos para compensar dt

        dx = p2.x - p1.x
        dy = p2.y - p1.y
        distancia = math.sqrt(dx**2 + dy**2)

        if distancia == 0:
            return 0, 0
        
        #para calcular la fuerza, usamos la formula F = G * maasa 1 * masa 2 / distancia **2  
        fuerza = gravedad * p1.masa * p2.masa / distancia**2
        angulo = math.atan2(dy, dx)

        fx = math.cos(angulo) * fuerza
        fy = math.sin(angulo) * fuerza

        return fx, fy


    def actualizar(self, planetas, dt): #vamos a actualizar su posicion en cada planeta  

        for p in planetas:

            total_fx = 0
            total_fy = 0

            for otro in planetas: #primero vamos a calcular todas las fuerzas en X e y que ejercern en unn mismo planeta

                if p == otro:
                    continue

                fx, fy = self.atraccion(p, otro) #tomamos la fuerzas que el otro ejerce sobre nuestro planeta 

                total_fx += fx
                total_fy += fy

            # aceleracion
            ax = total_fx / p.masa
            ay = total_fy / p.masa

            # actualizar velocidad usando dt
            p.vel_x += ax * dt
            p.vel_y += ay * dt

            # actualizar posicion usando dt
            p.x += p.vel_x * dt
            p.y += p.vel_y * dt

            p.orbita.append((p.x, p.y))


class Render:
 
    def dibujar(self, win, planeta): #win es la ventana , planeta el objeto

        x = planeta.x + WIDTH / 2
        y = planeta.y + HEIGHT / 2

        if len(planeta.orbita) > 2: # debe haber almenos 2 puntos, uno de X y otro de Y para dibujar la orbita
            puntos_actualizados = []

            for punto in planeta.orbita:

                px = punto[0] + WIDTH / 2
                py = punto[1] + HEIGHT / 2

                puntos_actualizados.append((px, py))

            pygame.draw.lines(win, planeta.color, False, puntos_actualizados, 2)#2 es el grosor de linea, 
            #creamos la linea de entre los puntos , formando la orbita
            #false es para no cerrar la figura

        pygame.draw.circle(win, planeta.color, (int(x), int(y)), planeta.radio)
        #esto directamente dibuja el planeta


# --------------- CREAMOS LOS PLANETAS ---------------

sol = Planeta(0, 0, 30, AMARILLO, 10000)

mercurio = Planeta(70,0,5,MARRON,0.5)
venus = Planeta(120,0,5,DORADO,0.8)
tierra = Planeta(200, 0, 10, AZUL, 1)
marte = Planeta(220,0,10.5,ROJO,1)
jupiter = Planeta(250,0,11,MARRONCLARO,2.5)
saturno = Planeta(280,0,11.5,AMARILLOOSCURO,2)
urano = Planeta(300,0,12,CELESTE,1.5)
neptuno = Planeta(320,0,12.5,AZULOSCURO,1.5)


# VELOCIDADES INICIALES

mercurio.vel_y = -3
venus.vel_y = -2
tierra.vel_y = -2
marte.vel_y = -2
jupiter.vel_y = -2
saturno.vel_y = -2
urano.vel_y = -2
neptuno.vel_y = -2


planetas = [sol, mercurio, venus, tierra, marte, jupiter, saturno, urano, neptuno]

fisica = Fisica()
render = Render()


# ----- loop principal -----------
 
TIME_SCALE = 100
ejecutando = True #permite que el programa se siga ejecutando cuando inicializa, que no se cierre de golpe, solamente cuando el usuario salga de la ventana
clock = pygame.time.Clock() #permite controlar el tiempo en relacion a los fps

while ejecutando:

    dt = clock.tick(60) / 1000 *TIME_SCALE   # calculamos el delta time
    WIN.fill(NEGRO) #se borra todo el frame anterior, se calcula la nueva posicion . Se hace esto 60 veces por segundos 


    for evento in pygame.event.get():#controlamos los movimientos del usuario, como cerrar la ventana

        if evento.type == pygame.QUIT: #ssi el usuario aprieta la X , se cierra la ventana y se corta el programa
            ejecutando = False

    fisica.actualizar(planetas, dt)

    for p in planetas:
        render.dibujar(WIN, p)

    pygame.display.update()#sirve para mostrar lo que se dibujo en cada frame

pygame.quit()

