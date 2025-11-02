# ui/app.py
import flet as ft
from ux.Lista import Lista


def main(page: ft.Page):
    lista = Lista([])

    # --- Preferencias de UI ---
    page.title = "Lista de la compra"
    page.padding = 16
    page.window_width = 420
    page.window_height = 680

    saved = (page.client_storage.get("theme_mode") or "").lower()
    page.theme_mode = ft.ThemeMode.DARK if saved == "dark" else ft.ThemeMode.LIGHT

    # --- Controles ---
    items_lv = ft.ListView(expand=True, spacing=8, padding=0)

    # ---- Render de la lista ----
    def render_list():
        items_lv.controls.clear()

        for i, texto in enumerate(lista.get_lista()):
            # Controles por item
            cb = ft.Checkbox(value=False)
            label = ft.Text(texto, size=16, no_wrap=False)
            delete_btn = ft.IconButton(icon=ft.icons.DELETE_OUTLINE, tooltip="Eliminar")

            def refresh(lbl=label, cbox=cb):
                if cbox.value:
                    lbl.style = ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH)
                    lbl.color = ft.colors.GREY
                else:
                    lbl.style = None
                    lbl.color = None
                lbl.update()

            cb.on_change = lambda e, f=refresh: f()
            delete_btn.on_click = lambda e, idx=i: (lista.eliminarElemento(idx), render_list())

            # Fila visual (sin Expanded ni ListTile avanzados)
            row = ft.Container(
                content=ft.Row(
                    controls=[cb, label, delete_btn],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=10,
                border_radius=12,
                bgcolor=ft.colors.SURFACE_VARIANT,  # si falla, cámbialo por ft.colors.GREY_200
            )

            items_lv.controls.append(row)

        items_lv.update()

    # ---- Acciones ----
    def add():
        texto = (new_item.value or "")
        if not lista.sumarElementos(texto):
            page.snack_bar = ft.SnackBar(ft.Text("Escribe un artículo (no vacío)."), open=True)
            page.update()
            return
        new_item.value = ""
        new_item.update()
        render_list()

    def clear_all(e):
        lista.limpiarLista()
        render_list()

    def toggle_theme(e=None):
        page.theme_mode = (
            ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        )
        page.client_storage.set(
            "theme_mode",
            "dark" if page.theme_mode == ft.ThemeMode.DARK else "light",
        )
        theme_btn.icon = (
            ft.icons.LIGHT_MODE if page.theme_mode == ft.ThemeMode.LIGHT else ft.icons.DARK_MODE
        )
        theme_btn.tooltip = "Modo claro" if page.theme_mode == ft.ThemeMode.LIGHT else "Modo oscuro"
        page.update()

    # ---- Inputs / Botones ----
    new_item = ft.TextField(
        label="Nuevo artículo",
        hint_text="Ej. Leche, Pan...",
        autofocus=True,
        on_submit=lambda e: add(),
        # `expand` puede no existir en versiones viejas; si te da error, quítalo
        # expand=True,
    )

    add_btn = ft.ElevatedButton("Añadir", icon=ft.icons.ADD, on_click=lambda e: add())
    clear_btn = ft.OutlinedButton("Limpiar lista", icon=ft.icons.CLEAR_ALL, on_click=clear_all)
    theme_btn = ft.IconButton(
        icon=ft.icons.LIGHT_MODE if page.theme_mode == ft.ThemeMode.LIGHT else ft.icons.DARK_MODE,
        tooltip="Modo claro" if page.theme_mode == ft.ThemeMode.LIGHT else "Modo oscuro",
        on_click=toggle_theme,
    )

    # ---- Layout ----
    page.add(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Text("Lista de la compra", size=22, weight=ft.FontWeight.BOLD),
                        theme_btn,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Row(
                    [new_item, add_btn],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                items_lv,
                clear_btn,
            ],
            spacing=16,
            expand=True,
        )
    )

    render_list()



