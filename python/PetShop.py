import tkinter as tk
from tkinter import messagebox, ttk

#classe principal

class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.fome = 50

    def apresentar(self):
        return f"nome:{self.nome}\nidade:{self.idade}\nfome:{self.fome}"

    def alimentar(self):
        self.fome -= 20

        if self.fome < 0:
            self.fome = 0

        return f"{self.nome} foi alimentado"

    def emitir_som(self):
        return "o animal fez um som"


class Cachorro(Animal):
    def emitir_som(self):
        return "Au! Au!"

class Gato(Animal):
    def emitir_som(self):
        return "Miau"

class Coelho(Animal):
    def emitir_som(self):
        return "(O Coelho fez um barulinho)"


class PetShop:

    def __init__(self):
        self.animais = []

    def adicionar_animal(self, animal):
        self.animais.append(animal)

    def listar_animais(self):
        return self.animais

    def buscar_animal(self, nome):
        for animal in self.animais:
            if animal.nome.lower() == nome.lower():
                return animal

        return None


class Aplicativo:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Pet Shop - Gerenciador de animais")
        self.janela.geometry("650x550")
        self.janela.configure(bg="#eeeeee")

        self.petshop = PetShop()

        titulo = tk.Label(
            janela,
            text="GERENCIDOR PET SHOP",
            font=("Arial", 20, "bold"),
            bg="#eeeeee"
        )
        titulo.pack(pady=15)

        frame_cadastro = tk.LabelFrame(
            janela,
            text="Cadastrar Animal",
            font=("Arial", 11, "bold"),
            bg="#eeeeee",
            padx=10,
            pady=10
        )
        frame_cadastro.pack(fill="x", padx=20)


        tk.Label (frame_cadastro, text="Nome:", bg="#eeeeee").grid(
            row=0, column=0, stick="w"
        )

        self.campo_nome = tk.Entry(frame_cadastro, width=25)
        self.campo_nome.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_cadastro, text="Idade", bg="#eeeeee").grid(
            row=1, column=0, stick="w"
        )

        self.campo_idade = tk.Entry(frame_cadastro, width=25)
        self.campo_idade.grid(
            row=1, column=1, padx=5, pady=5
        )

        tk.Label(frame_cadastro, text="Animal:", bg="#eeeeee").grid(
            row=2, column=0, stick="w"
        )

        self.tipo_animal = ttk.Combobox(
            frame_cadastro,
            values={"Cachorro", "Gato", "Coelho"},
            state="readonly",
            width=22
        )
        self.tipo_animal.grid(row=2, column=1, padx=5, pady=5)
        self.tipo_animal.current(0)


        botao_cadastrar = tk.Button(
            frame_cadastro,
            text="Cadastrar animal",
            command=self.cadastrar,
            bg="#4CAF50",
            fg="white"
        )
        botao_cadastrar.grid(
            row=3, column=0, columnspam=2, pady=10
        )

        frame_lista = tk.LabelFrame(
            janela,
            text="Animais Cadastrados",
            font=("Arial", 11, "bold"),
            bg="#eeeeee",
            padx=10,
            pady=10
        )
        frame_lista.pack(fill="both", expand=True, padx=20, pady=10)

        self.lista = tk.Listbox(
            frame_lista,
            
        )

        