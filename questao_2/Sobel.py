
import numpy as np


class Questao2:

    @staticmethod
    def sobel(img):

        altura, largura = img.shape

        # Kernel eixo x - variações horizontais
        gx = np.array([
            [-1, 0, 1],
            [-2, 0, 2],
            [-1, 0, 1]
        ])

        # Kernel eixo y - variações verticais
        gy = np.array([
            [-1, -2, -1],
            [0, 0, 0],
            [1, 2, 1]
        ])

        # Preenchimento das bordas
        canvas = np.pad(
            img,
            1,
            mode="edge"
        )

        # Matriz para armazenar a magnitude dos gradientes
        grad = np.zeros(
            (altura, largura),
            dtype=np.float64
        )

        # Percorre todos os pixels
        for i in range(altura):
            for j in range(largura):
                soma_x = 0.0
                soma_y = 0.0
                # Percorre a janela 3x3
                for x in range(3):
                    for y in range(3):
                        pixel = int(canvas[i + x, j + y])
                        soma_x += pixel * gx[x, y] # Aplica o gradiente horizontal
                        soma_y += pixel * gy[x, y] # Aplica o gradiente vertical

                # Calcula a magnitude do gradiente (combina) usando Pitágoras
                magnitude = np.sqrt(
                    soma_x ** 2 + soma_y ** 2
                )

                grad[i, j] = magnitude

        # Normaliza os gradientes para o intervalo 0-255
        maior_gradiente = np.max(grad)

        # Busca pela maior intensidade
        if maior_gradiente > 0:
            bordas = (grad / maior_gradiente) * 255
        else:
            bordas = grad

        return np.round(bordas).astype(np.uint8)