import flet as ft

class UI:
    def __init__(self):
        self.title = ft.Text("RUSSIAN ROULETTE", size=32, weight="bold", color="red700")
        self.status = ft.Text("Готовы?", size=20, italic=True)
        self.round = ft.Text("Заряд: 1/6", size=18)
        self.lives = ft.Text("❤️❤️❤️", size=20, color="pink")
        
        
        self.drum_img = ft.Image(
            src="https://cdn-icons-png.flaticon.com/512/5741/5741432.png",
            width=150,
            height=150,
            rotate=ft.transform.Rotate(0, alignment=ft.alignment.center),
            animate_rotation=ft.animation.Animation(300, ft.AnimationCurve.DECELERATE),
        )

        self.shoot_btn = ft.ElevatedButton(
            "ВЫСТРЕЛ", 
            icon=ft.icons.TARGET, 
            color="white", 
            bgcolor="red700",
            height=50
        )
        self.reset_btn = ft.TextButton("Перезарядить", icon=ft.icons.REFRESH)
    
    def build(self):
        return [
            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    self.title,
                    self.lives,
                    ft.Container(self.drum_img, padding=20),
                    self.status,
                    self.round,
                    ft.Divider(height=20, color="transparent"),
                    self.shoot_btn,
                    self.reset_btn
                ]
            )
        ]