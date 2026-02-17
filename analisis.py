import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Image
from reportlab.lib import colors


def cargar_datos(ruta):
    df = pd.read_csv(ruta)

    return df


def explorar(df):
    print('\n--- Primeras Filas ---')
    print(df.head())
    print('\n--- Informacion del DataFrame ---')
    print(df.info())
    print('\n--- Estadistica descriptiva ---')
    print(df.describe())


def salario_genero(df):
    promedio = df.groupby("gender")["salary"].mean().round(0)
    print('\n--- Salario promedio por genero ---')
    print(promedio)

    return promedio


def genero_mas_salario(valor):
    genero = valor.idxmax() #Obtener el genero con el salario promedio más alto
    salario = valor.max() #Obtener el valor del salario promedio más alto
    print(f'\n--- Genero con mayor salario: {genero}({salario}) ---')

    return genero,salario


def promedios(df):
    promedio_edad = df["age"].mean().round(0).astype(int)
    promedio_salario = df["salary"].mean().round(0).astype(int)
    mediana_salario = df['salary'].median().round(0).astype(int)
    desviacion_salario = df['salary'].std().round(0).astype(int)

    print('\n--- Datos ---')
    print(f'Promedio edad: {promedio_edad}')
    print(f'Promedio salario: {promedio_salario}')
    print(f'Mediana salario: {mediana_salario}')
    print(f'Desviacion estandar del salario: {desviacion_salario}')

    return promedio_edad, promedio_salario, mediana_salario, desviacion_salario


def rangos_edad(df):
    bins = [18, 30, 40, 50, 60, 100]
    labels = ["18-30", "31-40", "41-50", "51-60", "60+"]
    df["Rango Edad"] = pd.cut(df["age"], bins=bins, labels=labels)

    promedio_rango = df.groupby("Rango Edad")["salary"].mean().round(0)

    print('\n--- Promedio de salario por rango de edad ---')
    print(promedio_rango)

    return promedio_rango


def probabilidad_salario(df, valor):
    probabilidad = (df['salary'] > valor).mean() * 100

    print(f'\n--- Probabilidad de ganar {valor} = {probabilidad} ---')

    return probabilidad


def clasificiar_nivel_ingreso(valor):
    if valor > 8000:
        return 'Alto'
    elif valor > 6000:
        return 'Medio'
    else:
        return 'Bajo'
    

def generar_pdf(datadf, nombredf):
    docu = SimpleDocTemplate(nombredf)
    styles = getSampleStyleSheet()
    elemen = []

    estilo_personalizado = ParagraphStyle(
        'mi_estilo',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=16,
        textColor=colors.blue,
        spaceAfter=15
    )

    # ----- Título -----
    titulo = Paragraph("Reporte de Análisis de Salario", estilo_personalizado)
    elemen.append(titulo)
    elemen.append(Spacer(1, 20))
    
    # ----- Imágenes -----
    elemen.append(Image("Grafico_Genero.png", width=400, height=250))
    elemen.append(Spacer(1, 20))
    elemen.append(Image("Grafico_Rango_Edad.png", width=400, height=250))
    elemen.append(Spacer(1, 20))
    elemen.append(Image("Grafico_Distribucion_Salarios.png", width=400, height=250))
    elemen.append(Spacer(1, 20))

    # ----- Tabla -----
    data = [datadf.columns.tolist()] + datadf.values.tolist()
    tabla = Table(data)
    elemen.append(tabla)

    docu.build(elemen)

    print(f"\n--- PDF '{nombredf}' creado correctamente ---")


# ------- Grafico de barras verticales / Funcion -> plot("bar") -------
def grafico_salario_genero(promedio):
    plt.figure() # Iniciar Figura

    # Lista de colores
    colores = []

    for genero in promedio.index:
        if genero == "Female":
            colores.append("pink")
        elif genero == "Male":
            colores.append("blue")
        else:
            colores.append("grey")

    promedio.plot(kind='bar', color=colores)
    plt.title("Salario Promedio por Genero")
    plt.xlabel("Genero")
    plt.ylabel("Salario Promedio")
    plt.tight_layout()
    plt.savefig("Grafico_Genero.png") # Guardar Grafico
    print('\n--- Grafico de salario por genero realizado correctamente ---')
    plt.close() # Cerrar Figura


# ------- Grafico de barras horizontales / Funcion -> plot('barh) -------
def grafico_rango_edad(rangos):
    plt.figure()
    colores = ["green", "orange", "purple", "red", "blue"]
    rangos.plot(kind='barh', color=colores)
    plt.title("Salario promedio por rango de edad")
    plt.xlabel('Salario Promedio')
    plt.ylabel('Rango de edad')
    plt.tight_layout()
    plt.savefig('Grafico_Rango_Edad.png')
    print('\n--- Grafico de salario por rango de edad realizado correctamente ---')
    plt.close()


# ------- Histograma / Funcion -> plot('barh) -------
def grafico_distribucion_salarios(df):
    plt.figure()
    plt.hist(df['salary'], bins=20, color='lightblue', edgecolor='black')
    plt.title("Distribucion de Salarios")
    plt.xlabel("Salario")
    plt.ylabel('Frecuencia')
    plt.tight_layout()
    plt.savefig('Grafico_Distribucion_Salarios.png')
    print('\n--- Grafico de distribucion de salarios realizado correctamente ---')
    plt.close()

def dashboard_p(df):
    #crear los rangos de edad
    bins= [18,30,40,50,60,100]
    labels = ["18-30", "31-40", "41-50", "51-60", "60+"]
    df["Rango Edad"] = pd.cut(df["age"], bins=bins, labels=labels)
    #creamos la figura
    fig,axes = plt.subplots(2, 2, figsize=(15, 10))
    #fig.patch.set_facecolor() color de fondo


    #promedio por genero
    prome = df.groupby("gender")["salary"].mean()
    colores = []
    for genero in prome.index:
        if genero == "female":
            colores.append("pink")
        elif genero == "Male":
            colores.append("blue")
        else:
            colores.append("pink")

    axes[0,0].bar(prome.index,prome.values,color=colores)
    axes[0,0].set_title("salrio promedio por genero",fontsize=12,fontweight="bold")
    axes[0,0].set_xlabel("genero")
    axes[0,0].set_ylabel("salario")

    #histograma
    axes[0,1].hist(df["salary"],bins=10,color="orange",edgecolor="black")
    axes[0,1].set_title("distribucion de salarios")
    axes[0,1].set_xlabel("salario")
    axes[0,1].set_ylabel("frecuencia")


    #salarios por genero
    salariosfe=df[df["gender"]=="Female"]["salary"]
    salariosma=df[df["gender"]=="Male"]["salary"]

    axes[1,0].boxplot([salariosfe,salariosma],
    labels=["Femenino","Masculino"],
    patch_artist=True)
    axes[1,0].set_title("salario por genero")
    axes[1,0].set_ylabel("salario")


    #salario por rango de edad
    rango=df.groupby("Rango Edad")["salary"].mean()
    axes[1,1].bar(rango.index.astype(str),rango.values, color="purple")
    axes[1,1].set_title("salario por rango de edad") 
    axes[1,1].set_xlabel("salario")                 

    plt.suptitle("dashboard analisis de salarios",fontsize=16)
    plt.tight_layout()
    plt.show()

    



def main():
    df = cargar_datos('./data.csv')
    print(df)
    explorar(df)

    dashboard_p(df)     

    promedio_general_genero = salario_genero(df)

    grafico_salario_genero(promedio_general_genero)

    grafico_distribucion_salarios(df)

    genero_mayor, salario_mayor = genero_mas_salario(promedio_general_genero)

    promedio_edad, promedio_salario, mediana_salario, desviacion_salario = promedios(df)

    rangos = rangos_edad(df)

    grafico_rango_edad(rangos)

    prob_salario = probabilidad_salario(df, 8000)

    print('\n--- Clasificacion de nivel de ingreso ---')
    df['Nivel Salario'] = df['salary'].apply(clasificiar_nivel_ingreso)
    print(df)



    analisis = pd.DataFrame({
        "Indiciador": [
            "Salario Promedio Masculino",
            "Salario Promedio Femenino",
            "Genero con mayor Salario",
            "Edad Promedio",
            "Salario Promedio",
            "Mediana Salario",
            "Desviacion Estantar Salario",
            "Probabilidad Salario > 8000",
            "Clasificacion Salario"
        ],
        "Valor": [
            promedio_general_genero.get('Male', 0),
            promedio_general_genero.get('Female', 0),
            f"{genero_mayor} ({salario_mayor})",
            promedio_edad,
            promedio_salario,
            mediana_salario,
            desviacion_salario,
            prob_salario,
            df['Nivel Salario'].value_counts().to_dict()
        ]
    })


    # --- Guardar resultado en un excel ---

    analisis.to_csv("./analisis.csv", index=False)
    print('\n --- DataFrame final Guardado ---')

    generar_pdf(analisis, "Reporte de Analisis de Salario.pdf")
main()