from Image_Loader import ImageLoader
from questao_1.Ruido_e_Filtros import Questao1
from questao_2.Sobel import Questao2
from questao_3.Contador_de_Moedas import Questao3


def main():

    # Instanciando as classes
    loader = ImageLoader()
    img_cinza = loader.carregar(
        "Lenna.png", True
    )
    loader.mostrar(
        img_cinza,
        "Imagem Original"
    )

    # ------- QUESTÃO 1 -------#
    questao1 = Questao1()

    # Aplicar transformações
    img_sal_pimenta = questao1.ruido_sal_pimenta(img_cinza)
    media = questao1.filtro_media(img_sal_pimenta,janela=3)
    gaussiana = questao1.filtro_gaussiano(img_sal_pimenta)
    mediana = questao1.filtro_mediana(img_sal_pimenta, janela=3)

    # Exibindo imagens
    loader.mostrar(img_sal_pimenta,"Imagem com Ruído Sal e Pimenta")
    loader.mostrar(media,"Filtro da Média")

    loader.mostrar(gaussiana,"Filtro Gaussiano")

    # Exibindo o resultado
    loader.mostrar(mediana,"Filtro da Mediana")

    #------- QUESTÃO 2 -------#
    questao2 = Questao2()

    # Aplica o algoritmo Sobel
    sobel = questao2.sobel(img_cinza)

    # Exibe as bordas detectadas
    loader.mostrar(sobel,"Detecção de Bordas - Sobel")
    # ------- QUESTÃO 3 -------#
    questao3 = Questao3()

    coin = loader.carregar("moedas/moedas3.jpeg", True)
    loader.mostrar(coin, "Imagem Original")
    mascara = questao3.segmentar_moedas(coin)
    componentes = questao3.identificar_componentes(mascara)

    print("Componentes encontrados:", len(componentes))

    for i, componente in enumerate(componentes):
        print(f"\nMoeda {i + 1}")
        print("Área:", componente["area"])
        print("Posição:", componente["x"], componente["y"])
        print("Dimensões:", componente["largura"], "x", componente["altura"])

    loader.mostrar(mascara, "Imagem Segmentada")
    componentes = questao3.identificar_componentes(mascara)
    moedas = []
    print("\nContando moedas...\n")
    for i, componente in enumerate(componentes):
        valor = questao3.classificar_moeda(componente)
        moedas.append(valor)
        print(f"Moeda {i + 1}: R$ {valor:.2f}")

    total = questao3.calcular_valor_total(moedas)
    print(f"\nValor total: R$ {total:.2f}")

if __name__ == "__main__":
    main()