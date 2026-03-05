# %%
import pandas as pd

dados_recursos = {
    "Setor": [
        "Agropecuária",
        "Indústrias extrativas",
        "Indústrias de transformação",
        "Eletricidade e gás, água, esgoto e resíduos",
        "Construção",
        "Comércio",
        "Transporte, armazenagem e correio",
        "Informação e comunicação",
        "Atividades financeiras",
        "Atividades imobiliárias",
        "Outras atividades de serviços",
        "Administração pública",
        "Total"
    ],

    "Agropecuária": [66820, 29, 359, 0, 411, 0, 0, 0, 0, 9, 28, 0, 67657],
    "Indústrias extrativas": [0, 30735, 984, 0, 0, 7, 0, 0, 0, 81, 6, 0, 31813],
    "Indústrias de transformação": [66, 441, 1186534, 0, 2, 6197, 107, 371, 0, 9504, 8046, 0, 1210725],
    "Eletricidade e gás": [1, 0, 10, 83226, 0, 0, 0, 7, 0, 986, 84, 0, 84412],
    "Construção": [0, 181, 10, 0, 154903, 0, 1037, 188850, 0, 795, 674, 0, 156382],
    "Comércio": [0, 0, 22632, 0, 0, 405137, 185817, 680, 0, 668, 7026, 0, 437117],
    "Transporte": [186, 0, 1, 0, 0, 7, 0, 0, 0, 930, 4705, 0, 191468],
    "Informação": [0, 0, 651, 0, 0, 1134, 0, 48, 0, 645, 1188, 0, 192468],
    "Financeiras": [0, 0, 0, 0, 0, 0, 0, 403, 330236, 5306, 1177, 0, 337398],
    "Imobiliárias": [0, 0, 1030, 0, 0, 0, 3206, 0, 0, 209889, 0, 0, 209889],
    "Outros serviços": [0, 0, 72, 3181, 0, 0, 0, 0, 0, 2968, 662849, 0, 667508],
    "Administração pública": [0, 0, 0, 0, 0, 0, 0, 0, 0, 620, 17734, 222103, 247560],
    "Total atividades": [67072, 31385, 1212285, 86406, 155317, 413152, 190167, 190358, 330236, 232400, 703517, 222103, 3834397]
}

df_recursos = pd.DataFrame(dados_recursos)
df_recursos.set_index("Setor", inplace=True)

# %%
dados_consumoInterno = {
    "Setor": [
        "Agropecuária",
        "Indústrias extrativas",
        "Indústrias de transformação",
        "Eletricidade e gás, água, esgoto e resíduos",
        "Construção",
        "Comércio",
        "Transporte, armazenagem e correio",
        "Informação e comunicação",
        "Atividades financeiras",
        "Atividades imobiliárias",
        "Outras atividades de serviços",
        "Administração pública",
        "Total"
    ],

    "Agropecuária": [4171, 94, 26831, 1653, 44, 41, 1513, 7, 1381, 3, 309, 0, 36048],
    "Indústrias extrativas": [1, 1234, 7441, 261, 408, 26, 2872, 82, 671, 66, 5021, 0, 18082],
    "Indústrias de transformação": [72731, 70160, 604696, 18546, 1227, 14350, 43739, 7842, 23973, 2629, 72542, 0, 932435],
    "Eletricidade e gás": [17, 3181, 8531, 31128, 1525, 351, 1508, 623, 2079, 366, 4689, 0, 53997],
    "Construção": [320, 2482, 57780, 286, 16617, 133, 973, 455, 2682, 353, 5359, 0, 87440],
    "Comércio": [4503, 37, 44826, 12094, 458, 3950, 23840, 7262, 13256, 18856, 51970, 0, 181050],
    "Transporte": [0, 3, 48261, 1689, 804, 2230, 23665, 1949, 5756, 1459, 16529, 0, 102344],
    "Informação": [0, 0, 12571, 1960, 2272, 1752, 1766, 24416, 5983, 2760, 35359, 0, 88839],
    "Financeiras": [3198, 132, 5257, 1856, 582, 79, 3858, 15675, 47496, 3093, 36865, 0, 114760],
    "Imobiliárias": [660, 30, 3402, 506, 742, 7, 126, 393, 9054, 894, 2477, 0, 17734],
    "Outros serviços": [0, 27, 95374, 15248, 2153, 1451, 10060, 38178, 13671, 14859, 86603, 0, 280825],
    "Administração pública": [0, 0, 14769, 5722, 5350, 807, 2904, 5610, 9467, 755, 21942, 0, 68013],
    "Total atividades": [85602, 77379, 929739, 90949, 32182, 25176, 116823, 102493, 135469, 46090, 339665, 0, 1981567]
}

df_consumoInterno = pd.DataFrame(dados_consumoInterno)

# Define o setor como índice
df_consumoInterno.set_index("Setor", inplace=True)

# %%

dados_valorAdicionado = {
    "Setor": ["Total"],

    "Agropecuária": [31608],
    "Indústrias extrativas": [13732],
    "Indústrias de transformação": [278289],
    "Eletricidade e gás": [30416],
    "Construção": [68942],
    "Comércio": [256067],
    "Transporte": [89123],
    "Informação": [103629],
    "Financeiras": [222638],
    "Imobiliárias": [192155],
    "Outros serviços": [386683],
    "Administração pública": [179546],
    "Total atividades": [1852830]
}

df_Vab = pd.DataFrame(dados_valorAdicionado)

# Definir índice
df_Vab.set_index("Setor", inplace=True)

