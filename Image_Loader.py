
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


class ImageLoader:

    def __init__(self):
        self.dados = None
        self.color = True

    def carregar_cinza(self, caminho):
        # Abre e carrega a imagem em escala de cinza
        imagem = Image.open(caminho).convert("L")
        # Garante que os pixels fiquem entre valores inteiros
        self.dados = np.array(imagem, dtype=np.uint8)
        return self.dados

    def carregar(self, caminho, escala_cinza):
        imagem = Image.open(caminho)
        if escala_cinza:
            self.color = False
            imagem = imagem.convert("L")
        else:
            imagem = imagem.convert("RGB")

        self.dados = np.array(imagem, dtype=np.uint8)
        return self.dados

    def mostrar(self, imagem=None, titulo="Imagem"):
        if imagem is None:
            imagem = self.dados
        if imagem is None:
            raise ValueError("Nenhuma imagem foi carregada.")

        if self.color:
            plt.imshow(
                imagem,
                cmap="gray" if imagem.ndim == 2 else None,
                vmin=0 if imagem.ndim == 2 else None,
                vmax=255 if imagem.ndim == 2 else None
            )
        else:
            plt.imshow(imagem, cmap="gray", vmin=0, vmax=255)
        plt.title(titulo)
        plt.axis("off")
        plt.show()
