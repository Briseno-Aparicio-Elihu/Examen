import pandas as pd
import statistics

# Leer CSV
df = pd.read_csv('datos.csv')

#Frecuencias

frecuencia_absoluta = df['color'].value_counts()

frecuencia_relativa = (
    df['color'].value_counts(normalize=True) * 100
).round(2)

frecuencia_acumulada = frecuencia_absoluta.cumsum()

#Media

media_peso = round(df['peso'].mean(), 2)
media_altura = round(df['altura'].mean(), 2)
media_velocidad = round(df['velocidad'].mean(), 2)

#Mediana

mediana_peso = round(df['peso'].median(), 2)
mediana_altura = round(df['altura'].median(), 2)
mediana_velocidad = round(df['velocidad'].median(), 2)

#Moda

moda_peso = statistics.mode(df['peso'])
moda_altura = statistics.mode(df['altura'])
moda_velocidad = statistics.mode(df['velocidad'])