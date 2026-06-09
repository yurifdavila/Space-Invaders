# Arquivo: placar.py
from datetime import datetime
from PPlay.window import *
from PPlay.keyboard import *

def criaplacar(pontos, nome):
    data_hora_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{data_hora_atual}] jogador:{nome} Pontuação: {int(pontos)} pontos\n")

def exibir_ranking(janela):
    teclado = Window.get_keyboard()
    lista_jogadores = []
    try:
        with open("historico.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if "jogador:" in linha and "Pontuação:" in linha:
                    
                    partes_nome = linha.split("jogador:")
                    nome_e_resto = partes_nome[1].split(" Pontuação:")
                    nome = nome_e_resto[0].strip()
                    
                    
                    partes_pontos = nome_e_resto[1].split(" pontos")
                    pontos = int(partes_pontos[0].strip())
                    
                    
                    lista_jogadores.append((pontos, nome))
    except FileNotFoundError:
        pass

    lista_jogadores.sort(reverse=True, key=lambda x: x[0])

    top_5 = lista_jogadores[:5]

    while True:
        if teclado.key_pressed("escape"):
            break

        janela.set_background_color((0, 0, 0))
        
        janela.draw_text("TOP 5 - MELHORES PONTUAÇÕES", janela.width/2 - 180, 50, size=24, color=(255, 215, 0), font_name="Arial", bold=True)
        
        y_position = 150
        for i, jogador in enumerate(top_5):
            pontos_player, nome_player = jogador
            texto_colocacao = f"{i+1}° - {nome_player}: {pontos_player} pts"
            
            janela.draw_text(texto_colocacao, janela.width/2 - 120, y_position, size=20, color=(255, 255, 255), font_name="Arial", bold=True)
            y_position += 50 # Espaçamento vertical entre as linhas
            
        janela.draw_text("Pressione ESC para voltar", janela.width/2 - 110, y_position + 50, size=16, color=(150, 150, 150), font_name="Arial", bold=False)
        
        janela.update()