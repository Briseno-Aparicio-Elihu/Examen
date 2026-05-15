import matplotlib.pyplot as plt
from calculos import frecuencia_absoluta, frecuencia_relativa

def generar_graficas():

    #Barras

    plt.figure(figsize=(8,5))

    frecuencia_absoluta.plot(kind='bar')

    plt.title('Frecuencia Absoluta')
    plt.xlabel('Color')
    plt.ylabel('Frecuencia')

    plt.tight_layout()

    plt.savefig('barras.png')

    plt.close()

    #Pastel

    plt.figure(figsize=(7,7))

    frecuencia_relativa.plot(
        kind='pie',
        autopct='%1.1f%%'
    )

    plt.title('Frecuencia Relativa')

    plt.ylabel('')

    plt.tight_layout()

    plt.savefig('pastel.png')

    plt.close()

    #Poligono

    plt.figure(figsize=(8,5))

    plt.plot(
        frecuencia_absoluta.index,
        frecuencia_absoluta.values,
        marker='o'
    )

    plt.title('Polígono de Frecuencias')

    plt.xlabel('Color')
    plt.ylabel('Frecuencia')

    plt.grid(True)

    plt.tight_layout()

    plt.savefig('poligono.png')

    plt.close()