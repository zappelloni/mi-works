import pandas as pd
import matplotlib.pyplot as plt



def gerar_tabela(resultados):
    df = pd.DataFrame(resultados)

    df.to_csv(
        "output/resultados.csv",
        index=False
    )

    print(df)

    return df



def grafico_acuracia(df):
    medias = df.groupby("tecnica")["acerto"].mean()

    medias.plot(kind="bar")

    plt.title("Acuracia por Tecnica")

    plt.savefig(
        "output/graficos/acuracia.png"
    )

    plt.close()