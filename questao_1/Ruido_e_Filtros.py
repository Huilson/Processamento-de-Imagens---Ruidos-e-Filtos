import numpy as np

class Questao1:
    def __init__(self):
        pass

    @staticmethod
    def ruido_sal_pimenta(img, taxa_ruido=0.05):
        # Cópia da imagem
        copia = img.copy()

        # Tamanho da imagem (matriz)
        alt, lar = img.shape
        pixel_total = alt * lar

        # Calculo para pegar 5% dos pixels
        pixel_ruido = int((alt * lar) * taxa_ruido)
        # Pega posições aleatórias na matriz (sem repetir)
        indices = np.random.choice(
            pixel_total,
            pixel_ruido,
            replace=False
        )

        # Vetorização
        original = img.flatten()
        sal_pimenta = copia.flatten()

        # Aplicação do ruído usando imagem original como parâmetro
        for i in indices:
            if original[i] > 127:
                sal_pimenta[i] = 255  # Corrompendo pixel em preto
            else:
                sal_pimenta[i] = 0  # Corrompendo pixel em branco

        return sal_pimenta.reshape(alt, lar) #Reconstrói a matriz

    @staticmethod
    def filtro_media(img, janela=3):

        alt, lar = img.shape

        # Verifica se o tamanho da janela é válido
        if janela <= 0 or janela % 2 == 0:
            raise ValueError("O tamanho da janela deve ser positivo e ímpar.")

        # Calcula o tamanho do preenchimento
        padding = janela // 2

        # Preenche as bordas da imagem
        img_pad = np.pad(
            img,
            padding,
            mode="edge"
        )

        # Cria uma matriz para armazenar o resultado
        canvas = np.zeros(
            (alt, lar),
            dtype=np.uint8
        )

        # Percorre todos os pixels da imagem original
        for i in range(alt):
            for j in range(lar):
                soma = 0
                # Percorre a janela de vizinhança
                for x in range(janela):
                    for y in range(janela):
                        soma += int(img_pad[i + x, j + y]) # Cast para evitar problemas com overflow

                # Calcula a média aritmética dos pixels da janela
                media = soma / (janela * janela)
                # Armazena o resultado
                canvas[i, j] = round(media)
        return canvas

    @staticmethod
    def filtro_gaussiano(img, janela=3):
        alt, lar = img.shape

        # Kernel Gaussiano 3x3
        kernel = np.array([
            [1, 2, 1],
            [2, 4, 2],
            [1, 2, 1]
        ], dtype=np.float64)

        # Normalização do kernel
        kernel = kernel / 16

        # Preenchimento das bordas
        img_pad = np.pad(
            img,
            1,
            mode="edge"
        )

        # Matriz para armazenar o resultado
        canvas = np.zeros(
            (alt, lar),
            dtype=np.uint8
        )

        # Percorre todos os pixels
        for i in range(alt):
            for j in range(lar):
                soma = 0.0
                # Percorre a janela 3x3
                for x in range(3):
                    for y in range(3):
                        pixel = float(img_pad[i + x, j + y])
                        soma += pixel * kernel[x, y]

                # Armazena o resultado
                canvas[i, j] = round(soma)

        return canvas

    @staticmethod
    def filtro_mediana(img, janela=3):

        alt, lar = img.shape

        # Verifica se o tamanho da janela é válido
        if janela <= 0 or janela % 2 == 0:
            raise ValueError("O tamanho da janela deve ser positivo e ímpar.")

        # Calcula o preenchimento das bordas
        padding = janela // 2

        # Preenche as bordas da imagem
        img_pad = np.pad(
            img,
            padding,
            mode="edge"
        )

        # Cria uma matriz para armazenar o resultado
        canvas = np.zeros(
            (alt, lar),
            dtype=np.uint8
        )

        # Percorre todos os pixels da imagem
        for i in range(alt):
            for j in range(lar):
                vizinhanca = []

                # Percorre a janela de vizinhança
                for x in range(janela):
                    for y in range(janela):
                        pixel = int(img_pad[i + x, j + y])
                        vizinhanca.append(pixel)

                # Ordena os valores da vizinhança
                vizinhanca.sort()

                # Obtém o elemento central
                indice_mediana = len(vizinhanca) // 2
                mediana = vizinhanca[indice_mediana]

                # Armazena o resultado
                canvas[i, j] = mediana

        return canvas