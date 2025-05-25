import pandas as pd
import matplotlib.pyplot as plt

def draw_dependency_graph(file_path, figure=None):
    df = pd.read_excel(file_path)

    if figure is None:
        figure = plt.figure(figsize=(15, 7))

    figure.clear()

    ax = figure.add_subplot(111)
    ax.plot(df['Год'], df['С учетом Kt, чел.ч'])
    ax.set_xlabel('Год')
    ax.set_ylabel('С учетом Kt, чел.ч')
    ax.set_title('Зависимость трудоемкости от года')
    
    return figure