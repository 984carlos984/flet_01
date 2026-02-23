import flet as ft

def main(page: ft.Page):
    page.title = "Flet - estructuras"
    page.window.min_width = 900
    page.window.min_height = 600
    #prueba descomentando la siguiente línea:
    #page.window.maximized=True

    #Manejo de estilos
    estilo_texto = ft.TextStyle(
        bgcolor="#f6e7af", #color de fondo
        color="#2856b3", #color de texto
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=28
    )
    
    # Nuevos estilos para texto2 y texto3
    estilo_texto2 = ft.TextStyle(
        bgcolor="#ffcccc",
        color="#cc0000",
        weight=ft.FontWeight.W_900,
        font_family="Verdana",
        size=32,
        italic=True
    )
    
    estilo_texto3 = ft.TextStyle(
        bgcolor="#e0e0e0",
        color="#333333",
        weight=ft.FontWeight.NORMAL,
        font_family="Courier New",
        size=24,
        decoration=ft.TextDecoration.UNDERLINE
    )

    #se crean los componentes
    #texto con aplicación de estilos
    texto1 = ft.Text("Arriba", style=estilo_texto)
    texto2 = ft.Text("Medio", style=estilo_texto2) #crea otros estilos para texto2
    texto3 = ft.Text("Abajo", style=estilo_texto3) #crea otros estilos para texto3
    
    page.add(texto1, texto2, texto3)

if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8550)
