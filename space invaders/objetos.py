from PPlay.sprite import*
from PPlay.gameimage import*
from PPlay.window import*
fundo = GameImage("fundo.png")
jogar = Sprite("Jogar.png")
rank = Sprite("Rank.png")
Dif = Sprite("Dificuldade.png")
sair = Sprite("Sair.png")
m = Sprite("M.png")
f = Sprite("F.png")
d = Sprite("D.png")
nave = Sprite("foguete.png")
inimigo = Sprite("inimigo.png")
def menu_difi(janela,d,m,f):
    d.set_position(janela.width/2 -d.width/2,janela.height/2- 2.5*d.height)
    f.set_position(janela.width/2 - f.width/2,janela.height/2 - f.height)
    m.set_position(janela.width/2 - m.width/2,janela.height/2 - 0.5*m.height)