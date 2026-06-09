import objetos
from PPlay.window import*
from PPlay.mouse import*
from objetos import menu_difi
def escolher_dif(janela):
    #menu_difi(janela,objetos.d,objetos.m,objetos.f)
    mouse = Window.get_mouse()
    dificuldade = 0
    objetos.d.set_position(janela.width/2 -objetos.d.width/2,janela.height/2- 2.5*objetos.d.height)
    objetos.f.set_position(janela.width/2 - objetos.f.width/2,janela.height/2 - objetos.f.height)
    objetos.m.set_position(janela.width/2 - objetos.m.width/2,janela.height/2 - 0.5*objetos.m.height)
    while True:
        objetos.fundo.draw()
        objetos.d.draw()
        objetos.m.draw()
        objetos.f.draw()

        if mouse.is_over_object(objetos.d) and mouse.is_button_pressed(1):
            dificuldade = "dificil"
            break
        if mouse.is_over_object(objetos.m) and mouse.is_button_pressed(1):
            dificuldade = "media"
            break
        if mouse.is_over_object(objetos.f) and mouse.is_button_pressed(1):
            dificuldade = "facil"
            break
        janela.update()
    return dificuldade