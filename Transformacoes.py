import glfw
from OpenGL.GL import *
import math

vertices =  (
    (-0.2, -0.2),
    (0.2, -0.2),
    (0.0, 0.2)
)

def init():
    # Define a cor de fundo da janela (Branco)
    glClearColor(0, 0, 0, 1)

def translacao(v, tx, ty):
    novo = []
    for x,y in v:
        novo.append([x+tx, y+ty])
    return novo

def rotacao(v, grau):
    rad = math.radians(grau)
    novo = []
    for x,y in v:
        nx = x * math.cos(rad) - y * math.sin(rad)
        ny = x * math.sin(rad) + y * math.cos(rad)
        novo.append([nx, ny])
    return novo

def escala(v, ex, ey):
    novo = []
    for x,y in v:
        novo.append([x*ex, y*ey])
    return novo

def render(v):
    glBegin(GL_TRIANGLES)
    for x, y in v:
        glVertex2f(x,y)
    glEnd()

def main():
    if not glfw.init(): # Inicializa a biblioteca glfw com verificação de segurança
        return
        
    window = glfw.create_window(800, 600, "Matriz de transformação", None, None)
    if not window:
        glfw.terminate()
        return
        
    glfw.make_context_current(window) # Cria o contexto

    init()
    v = translacao(vertices, 0.5, 0.0)
    e = escala(vertices, 1.5, 1.5)
    r = rotacao(vertices, 180)

    while not glfw.window_should_close(window): # Roda enquanto não fecha a janela
        glfw.poll_events() # CORRIGIDO: Adicionado os () que faltavam no original
        glColor3f(1,0,0)
        render(e)
        glColor3f(0,0,1)
        render(v)
        glColor3f(1,1,1)
        render(vertices)
        glColor3f(0,1,0)
        render(r)
        glfw.swap_buffers(window)
        
    glfw.terminate()

if __name__ == "__main__":
    main()