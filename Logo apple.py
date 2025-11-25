import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import requests
from io import BytesIO

def exibir_logo_apple_de_url(url_imagem):
    try:
        # Faz uma requisição HTTP para obter o conteúdo da imagem
        response = requests.get(url_imagem)
        response.raise_for_status() # Lança um erro para códigos de status ruins (4xx ou 5xx)

        # Carrega a imagem diretamente da memória (BytesIO) usando Matplotlib
        img = mpimg.imread(BytesIO(response.content))

        # --- Configuração do Gráfico ---
        fig, ax = plt.subplots(figsize=(7, 7))
        
        # Exibe a imagem
        ax.imshow(img)
        
        # Oculta os eixos e os ticks para uma visualização limpa
        ax.axis('off') 
        ax.set_title("Logotipo da Apple", fontsize=16)

        plt.show()

    except requests.exceptions.RequestException as e:
        print(f"Erro ao baixar a imagem: {e}")
    except Exception as e:
        print(f"Erro ao exibir a imagem: {e}")

# URL da imagem do logotipo da Apple que você enviou (ou similar de alta qualidade)
# Usei um URL público de uma imagem do logotipo da Apple em alta qualidade.
# Se você tiver um URL específico da sua imagem, pode substituí-lo aqui.
url_do_logo = "https://images.vexels.com/media/users/3/139567/isolated/lists/582aca4000ab46231333a1df893c947e-logotipo-da-apple.png"

# Chama a função para exibir o logotipo
exibir_logo_apple_de_url(url_do_logo)