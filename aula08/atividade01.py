import pandas as pd
import numpy as np  

# Obtendo Dados
try:
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    df_estelionato = df_ocorrencias[['mes_ano', 'estelionato']]

    df_ordenados = df_estelionato.groupby('mes_ano', as_index=False)['estelionato'].sum()

    print('Lista mês/ano de Registros de Estelionatos:')
    print(df_ordenados)

except Exception as e:
    print(f'Erro ao obter dados {e}')

# Obtendo Informações
try:
    array_estelionato = np.array(df_ordenados['estelionato'])

    # Obtendo medidas de tendência central
    media = np.mean(array_estelionato)
    mediana = np.median(array_estelionato)
    distancia_media_mediana = (media - mediana) / mediana

    print('\nMedidas de Tendência Central:')
    print(f'Média: {media:.3f}')
    print(f'Mediana: {mediana:.3f}')
    print(f'Distância Média Mediana: {distancia_media_mediana:.3f}')

except Exception as e:
    print(f'Erro ao obter informações {e}')


# Obtendo medidas estatísticas
try:
    q1 = np.quantile(array_estelionato, .25)
    q2 = np.quantile(array_estelionato, .50)
    q3 = np.quantile(array_estelionato, .75)

    df_estelionato_menores = df_ordenados[df_ordenados['estelionato'] < q1]

    df_estelionato_maiores = df_ordenados[df_ordenados['estelionato'] > q3]

    print('\nMês/Ano de menores concentração de registros de estelionatos:')
    print(df_estelionato_menores.sort_values(by='estelionato').head(10))

    print('\nMês/Ano de maiores concentração de registros de estelionatos:')
    print(df_estelionato_maiores.sort_values(by='estelionato', ascending=False).head(10))

except Exception as e:
    print(f'Erro ao obter medidas estatisticas {e}')

