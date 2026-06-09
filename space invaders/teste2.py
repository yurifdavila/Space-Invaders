import random
from PPlay.sprite import *
from PPlay.window import *
from PPlay.keyboard import *
import objetos
import placar
def geracaoini(inicial_x,inicial_y,altura,largura,espacox,espacoy,inimigos):
    for i in range(2):
        linhas = []
        
        for j in range(11):
            tmpinimigo = Sprite("inimigo.png")
            tmpinimigo.x = inicial_x + j*(largura + espacox)
            tmpinimigo.y = inicial_y + i*(altura + espacoy)
            linhas.append(tmpinimigo)
        inimigos.append(linhas)
def game(dificuldade,janela):
    
    janela.set_title("Space invaders")
    teclado = Window.get_keyboard()


    velocidade_nave = 400
    xnave = janela.width / 2 - objetos.nave.width / 2
    ynave = janela.height - objetos.nave.height - 20
    objetos.nave.set_position(xnave, ynave)


    dificuldade = "dificil"  

    if dificuldade == "facil":
        velocidade_tiro = 600
        intervalo_tiro = 0.3
    elif dificuldade == "medio":
        velocidade_tiro = 400
        intervalo_tiro = 0.6
    elif dificuldade == "dificil":
        velocidade_tiro = 250
        intervalo_tiro = 1.0
    temptiro = 0
    velocidaded = 50
    intd = 0.1
    vidas = []
    vida = 3
    tiros = []
    inimigos = []
    tempo_desde_ultimo_tiro = 0
    inicial_x = 200
    inicial_y = 100
    altura = objetos.inimigo.height
    largura = objetos.inimigo.width
    espacox = largura/2
    espacoy = altura/2
    velocidade_inimigos = 100
    direcao = 1
    descida = 20
    fps = 0
    frames = 0
    tempo_fps = 0
    aleatorio1 = 0
    aleatorio2 = 0
    tirosinimigos = []
    tempo_invencivel = 0
    invencivel = False
    pontos = 0
    temacerto = 0
    geracaoini(inicial_x,inicial_y,altura,largura,espacox,espacoy,inimigos)
    for k in range(3):
        temvida = Sprite("vida.png")
        temvida.y = 20
        temvida.x = janela.width*0.75+ k*(temvida.width*1.5)
        vidas.append(temvida)


    while True:
        janela.set_background_color((0, 0, 0)) 
        objetos.fundo.draw()
        dt = janela.delta_time()
        tempo_desde_ultimo_tiro += dt
        temptiro += dt
        tempo_fps += dt
        frames += 1
        temacerto +=dt
        if invencivel:
            tempo_invencivel += dt

            if tempo_invencivel >= 1:
                invencivel = False
        aleatorio1 = random.randint(0,len(inimigos)-1)
        aleatorio2 = random.randint(0,len(inimigos[aleatorio1])-1)
        if aleatorio1 < len(inimigos):
            if aleatorio2 < len(inimigos[aleatorio1])and temptiro >= 1:
                atirador = inimigos[aleatorio1][aleatorio2]
                tiroinimigo = Sprite("tiro.png")
                tiroinimigo.set_position(atirador.x,atirador.y)
                tirosinimigos.append(tiroinimigo)
                temptiro = 0

        if tempo_fps >= 1:
            fps = frames
            frames = 0
            tempo_fps = 0
        objetos.nave.draw()
    
        if teclado.key_pressed("a"):
            xnave -= velocidade_nave * dt
        if teclado.key_pressed("d"):
            xnave += velocidade_nave * dt

        xnave = max(0, min(xnave, janela.width - objetos.nave.width))
        objetos.nave.set_position(xnave, ynave)

        
        if teclado.key_pressed("space") and tempo_desde_ultimo_tiro >= intervalo_tiro:
            tiro = Sprite("tiro.png")
            
            
            tiro_x = xnave + (objetos.nave.width / 2) - (tiro.width / 2)
            tiro_y = ynave
            tiro.set_position(tiro_x, tiro_y)

            tiros.append(tiro)
            tempo_desde_ultimo_tiro = 0
        for tiro in tirosinimigos[:]:
            tiro.y += 300*dt
            if tiro.y > janela.height:
                tirosinimigos.remove(tiro)
            if tiro.y >= ynave:
                if not invencivel:
                    if tiro.collided(objetos.nave):
                        vida -= 1
                        tirosinimigos.remove(tiro)
                        xnave = janela.width / 2 - objetos.nave.width / 2
                        objetos.nave.set_position(xnave,ynave)
                        invencivel = True
                        tempo_invencivel = 0
                        vidas.pop()
        if vida == 0:
            break
                    
        for tiro in tiros[:]:

            tiro.y -= velocidade_tiro * dt

            if tiro.y < -tiro.height:
                tiros.remove(tiro)
                continue

            topo_inimigos = None
            base_inimigos = 0

            for linha in inimigos:
                for inimigo in linha:

                    if topo_inimigos is None:
                        topo_inimigos = inimigo.y

                    topo_inimigos = min(topo_inimigos, inimigo.y)
                    base_inimigos = max(base_inimigos, inimigo.y + inimigo.height)

            if topo_inimigos is not None:

                if topo_inimigos <= tiro.y <= base_inimigos:

                    colidiu = False

                    for linha in inimigos[:]:
                        for inimigo in linha[:]:

                            if tiro.collided(inimigo):

                                linha.remove(inimigo)
                                tiros.remove(tiro)
                                pontos += (1000/temacerto)
                                temacerto = 0
                                inimigos = [l for l in inimigos if len(l) > 0]
                                colidiu = True
                                break

                        if colidiu:
                            break
        if len(inimigos) == 0:
            tiros.clear()
            tirosinimigos.clear()
            geracaoini(inicial_x,inicial_y,altura,largura,espacox,espacoy,inimigos)
            velocidade_tiro -= 50
            intervalo_tiro += 0.1
            direcao = 1

        
        bateu = False
        for linha in inimigos:
            for inimigo in linha:

                inimigo.x += velocidade_inimigos * direcao * dt

            
                if inimigo.x <= 0:
                    bateu = True

                if inimigo.x + inimigo.width >= janela.width:
                    bateu = True
        if bateu:

            direcao *= -1

            for linha in inimigos:
                for inimigo in linha:
                    inimigo.y += descida
                    if inimigo.y == (objetos.nave.y - objetos.nave.height/2):
                        break
                    
        for linha in inimigos:
            for inimigo in linha:
                inimigo.draw()


        objetos.nave.draw()
        for tiro in tirosinimigos:
            tiro.draw()

        for tiro in tiros:
            tiro.draw()
        for vi in vidas:
            vi.draw()


        janela.draw_text(
        f"FPS: {fps}",
        10,
        10,
        size=30,
        color=(0,0,0),
        font_name="Arial",
        bold=True
    )   
        janela.draw_text(
        f"PONTUAÇÃO: {pontos}",
        1600,
        10,
        size=30,
        color=(0,0,0),
        font_name="Arial",
        bold=True
    )
        
        janela.update()
    nome = input("Digite seu nome")
    placar.criaplacar(pontos,nome)
    return pontos