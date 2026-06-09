from PPlay.window import*
from PPlay.sprite import*
from PPlay.sprite import*
from PPlay.keyboard import*
from PPlay.mouse import*
from PPlay.mouse import *
janela = Window(1920,1080)
from modos import escolher_dif
import objetos
import teste2
import placar
dif = "facil"
 
janela.set_title("SPACE INV")
estado = "menu"
mouse = Window.get_mouse()

while True:
    janela.set_background_color((20,20,20))
    objetos.fundo.draw()
    objetos.jogar.set_position(janela.width/2 - objetos.jogar.width/2,janela.height/2 - 2.5*objetos.jogar.height)
    objetos.Dif.set_position(janela.width/2 - objetos.Dif.width/2,janela.height/2 - objetos.Dif.height)
    objetos.rank.set_position(janela.width/2 - objetos.rank.width/2,janela.height/2 + 0.5*objetos.rank.height )
    objetos.sair.set_position(janela.width/2 - objetos.sair.width/2,janela.height/2 +2*objetos.sair.height)
    if estado == "menu":
        objetos.jogar.draw()
        objetos.Dif.draw()
        objetos.rank.draw()
        objetos.sair.draw()
        if mouse.is_over_object(objetos.jogar) and mouse.is_button_pressed(1):
            estado = "jogando"
            teste2.game(dif,janela)
            janela.delay(150)
        elif mouse.is_over_object(objetos.Dif) and mouse.is_button_pressed(1):
            estado = "dificuldade"
            dif = escolher_dif(janela)
            janela.delay(150)
        elif mouse.is_over_object(objetos.rank) and mouse.is_button_pressed(1):
            estado = "rank"
            placar.exibir_ranking(janela)
            janela.delay(150)
        elif mouse.is_over_object(objetos.sair) and mouse.is_button_pressed(1):
            break
    janela.update()