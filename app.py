import flet as ft
import asyncio
import math
from game import Game
from ui import UI

class RouletteApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = 'Death Game'
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        
        # Настройки игры: 1 пуля, 3 жизни
        self.game = Game(bullets=1, lives=3)
        self.ui = UI()

        # Звуки
        self.snd_shot = ft.Audio(src="https://www.myinstants.com/media/sounds/desert-eagle-gunshot.mp3")
        self.snd_click = ft.Audio(src="https://www.myinstants.com/media/sounds/revolver_click.mp3")
        self.page.overlay.extend([self.snd_shot, self.snd_click])

        self.bind_events()
        self.page.add(*self.ui.build())
        self.update_lives_ui()

    def bind_events(self):
        self.ui.shoot_btn.on_click = self.shoot
        self.ui.reset_btn.on_click = self.restart

    def update_lives_ui(self):
        self.ui.lives.value = "❤️" * self.game.lives
    
    async def animate_drum(self):
        
        self.ui.drum_img.rotate.angle += math.pi / 3  
        self.ui.drum_img.update()
        await asyncio.sleep(0.3)
    
    async def shoot(self, e):
        if not self.game.alive: return
        
        self.ui.shoot_btn.disabled = True
        self.page.update()

        await self.animate_drum()
        result = self.game.shot()

        if result == "boom" or result == "wounded":
            self.snd_shot.play()
            self.ui.status.value = "BOOM! Попадание!"
            self.ui.status.color = "red"
            if result == "boom":
                self.show_dialog("RIP", "Вы потратили все жизни.")
        else:
            self.snd_click.play()
            self.ui.status.value = "Щелчок... Пусто."
            self.ui.status.color = "green"

        self.update_lives_ui()
        self.ui.round.value = f"Заряд: {self.game.current_position}/6"
        self.ui.shoot_btn.disabled = False
        self.page.update()

    async def restart(self, e):
        self.game.reset()
        self.ui.status.value = "Барабан заряжен"
        self.ui.status.color = "white"
        self.ui.round.value = "Заряд: 1/6"
        self.update_lives_ui()
        self.ui.drum_img.rotate.angle = 0
        self.page.update()

    def show_dialog(self, title, message):
        dlg = ft.AlertDialog(
            title=ft.Text(title),
            content=ft.Text(message),
            actions=[ft.TextButton("OK", on_click=lambda e: self.close_dialog())],
        )
        self.page.dialog = dlg
        dlg.open = True
        self.page.update()

    def close_dialog(self):
        self.page.dialog.open = False
        self.page.update()