import sys
import flet as ft
if sys.platform.startswith('win'):
    from UI.windouse.interfaz import main
    ft.app(target=main)
elif sys.platform.startswith('linux'):
    from UI.linux.interfaz import main
    ft.run(main)

