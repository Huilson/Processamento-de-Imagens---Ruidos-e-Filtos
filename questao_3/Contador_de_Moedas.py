import numpy as np

class Questao3:

    @staticmethod
    def segmentar_moedas(coins):
        limiar = 180 # Margem de corte
        mascara = coins < limiar # Matriz booleana
        return (mascara * 255).astype(np.uint8)

    @staticmethod
    def identificar_componentes(mascara, area_minima=1000):
        alt, lar = mascara.shape
        canvas = np.zeros((alt, lar), dtype=bool)
        componentes = [] # Dicionário para armazenar dados da contagem de pixels brancos

        # Percorre todos os pixels da imagem
        for i in range(alt):
            for j in range(lar):
                # Ignora pixels pretos e já visitados
                if mascara[i, j] == 0 or canvas[i, j]:
                    continue

                # Inicia uma nova região
                pilha = [(i, j)]
                canvas[i, j] = True # pixel inicial
                area = 0

                menor_x = maior_x = j
                menor_y = maior_y = i

                # Busca todos os pixels conectados
                while pilha:
                    y, x = pilha.pop()
                    area += 1

                    # Atualiza os limites da região
                    menor_x = min(menor_x, x)
                    maior_x = max(maior_x, x)

                    menor_y = min(menor_y, y)
                    maior_y = max(maior_y, y)

                    # Verifica os 8 vizinhos
                    for dy in [-1, 0, 1]:
                        for dx in [-1, 0, 1]:
                            ny = y + dy
                            nx = x + dx

                            # Verifica se está dentro da imagem
                            if (0 <= ny < alt and
                                0 <= nx < lar):
                                if (mascara[ny, nx] == 255 and
                                    not canvas[ny, nx]):
                                    canvas[ny, nx] = True
                                    pilha.append((ny, nx))

                # Ignora regiões muito pequenas
                if area >= area_minima:

                    componentes.append({
                        "area": area,
                        "x": menor_x,
                        "y": menor_y,
                        "largura": maior_x - menor_x + 1,
                        "altura": maior_y - menor_y + 1
                    })

        return componentes

    @staticmethod
    def classificar_moeda(componente):
        lar = componente["largura"]
        alt = componente["altura"]
        diametro = (lar + alt) / 2

        # Conforme o diametro de cada moeda é possível saber seu valor
        if diametro >= 320: # 1 pila
            return 1.00
        elif diametro >= 295: # 0,25 pila
            return 0.25
        elif diametro >= 265: # 0,50 pila
            return 0.50
        else: # 0,10 pila
            return 0.10

    @staticmethod
    def calcular_valor_total(moedas):
        # Função de contagem de moedas
        total = 0
        for moeda in moedas:
            total += moeda
        return total
