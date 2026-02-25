import flet as ft

def main(page:ft.Page):
    page.title="Flet - estructuras"
    page.window.min_width = 900
    page.window.min_height = 600

    page.window.maximized = True

    #Manejo de estilos
    estilo_texto=ft.TextStyle(
        bgcolor="#f6e7af", #Color de fondo
        color="#2856b3", #Color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=28
    )

    #Se crean los componentes
    #Texto con aplicación de estilos
    texto1=ft.Text("Arriba", style=estilo_texto)
    texto2=ft.Text("Medio") #Crea otros estilos para texto2
    texto3=ft.Text("Abajo") #Crea otros estilos para texto3
    page.add(texto1,texto2,texto3)