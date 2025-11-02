# main.py
import flet as ft
from ui.app import main as ui_main  # importa la función main(page)

if __name__ == "__main__":
    # Usa el enum de vista para que el linter no moleste
    ft.app(target=ui_main, view=ft.AppView.WEB_BROWSER)
