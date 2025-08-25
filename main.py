from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
import random

class FilmeApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        titulo = Label(text=" Sugeridor de Filmes ",
                       font_size=28,
                       size_hint=(1, 0.2),
                       bold=True)

        self.nome_input = TextInput(
            hint_text="Digite seu nome...",
            multiline=False,
            font_size=20,
            size_hint=(1, 0.15)
        )

        self.spinner = Spinner(
            text="Escolha um gênero",
            values=("Ação", "Comédia", "Animação"),
            size_hint=(1, 0.15),
            font_size=18
        )

        botao = Button(
            text=" Sugerir Filme",
            font_size=22,
            background_color=(0.2, 0.6, 1, 1),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.15)
        )
        botao.bind(on_press=self.sugerir_filme)

        limpar_btn = Button(
            text=" Limpar",
            font_size=20,
            background_color=(1, 0.2, 0.2, 1),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.15)
        )
        limpar_btn.bind(on_press=self.limpar)

        self.resultado = Label(
            text="",
            font_size=22,
            size_hint=(1, 0.4)
        )

        layout.add_widget(titulo)
        layout.add_widget(self.nome_input)
        layout.add_widget(self.spinner)
        layout.add_widget(botao)
        layout.add_widget(limpar_btn)
        layout.add_widget(self.resultado)

        return layout

    def sugerir_filme(self, instance):
        nome = self.nome_input.text.strip()
        genero = self.spinner.text

        filmes_acao = [("Matrix", 1999), ("John Wick", 2014), ("Mad Max: Estrada da Fúria", 2015)]
        filmes_comedia = [("As Branquelas", 2004), ("Todo Mundo em Pânico", 2000), ("Gente Grande", 2010)]
        filmes_animacao = [("Toy Story", 1995), ("O Rei Leão", 1994), ("Procurando Nemo", 2003)]

        if nome == "":
            self.resultado.text = " Por favor, digite seu nome."
        elif genero == "Escolha um gênero":
            self.resultado.text = " Por favor, escolha um gênero."
        else:
            if genero == "Ação":
                filme, ano = random.choice(filmes_acao)
            elif genero == "Comédia":
                filme, ano = random.choice(filmes_comedia)
            elif genero == "Animação":
                filme, ano = random.choice(filmes_animacao)
            else:
                self.resultado.text = " Gênero inválido."
                return

            self.resultado.text = f"Olá, {nome}! Sua sugestão de filme de {genero} é: {filme} ({ano}). "

    def limpar(self, instance):
        self.nome_input.text = ""
        self.spinner.text = "Escolha um gênero"
        self.resultado.text = ""

if __name__ == "__main__":
    FilmeApp().run()
