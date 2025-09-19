#Kaian Moura

import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import numpy as np

def draw_plot():
    # Lê os dados do arquivo CSV com informações de nível do mar
    df = pd.read_csv('epa-sea-level.csv')

    # Cria gráfico de dispersão usando Ano como eixo x e Nível do Mar Ajustado CSIRO como eixo y
    plt.figure(figsize=(12, 8))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], alpha=0.6, s=20, color='blue')

    # Cria primeira linha de melhor ajuste usando todos os dados (1880-2014)
    # Calcula a regressão linear para prever até 2050
    slope1, intercept1, r_value1, p_value1, std_err1 = stats.linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Cria anos de 1880 até 2050 para a linha de previsão
    years_extended = np.arange(1880, 2051)
    line1 = slope1 * years_extended + intercept1
    plt.plot(years_extended, line1, 'r-', label=f'Linha de ajuste 1880-2014', linewidth=2)

    # Cria segunda linha de melhor ajuste usando apenas dados de 2000 em diante
    # Filtra dados a partir do ano 2000
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, r_value2, p_value2, std_err2 = stats.linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    # Cria anos de 2000 até 2050 para a segunda linha de previsão
    years_recent = np.arange(2000, 2051)
    line2 = slope2 * years_recent + intercept2
    plt.plot(years_recent, line2, 'g-', label=f'Linha de ajuste 2000-2014', linewidth=2)

    # Adiciona rótulos dos eixos e título do gráfico
    plt.xlabel('Year', fontsize=12)
    plt.ylabel('Sea Level (inches)', fontsize=12)
    plt.title('Rise in Sea Level', fontsize=14, fontweight='bold')
    
    # Adiciona legenda para distinguir as duas linhas de tendência
    plt.legend()
    
    # Adiciona grade para melhor visualização
    plt.grid(True, alpha=0.3)
    
    # Ajusta layout para melhor apresentação
    plt.tight_layout()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()

#agora é rodar o main.py