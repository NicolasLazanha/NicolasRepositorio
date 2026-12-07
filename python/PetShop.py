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
            values=["Cachorro", "Gato", "Coelho"],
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
            row=3, column=0, columnspan=2, pady=10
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
            height=8,
            font=("Arial", 11)
        )
        self.lista.pack(fill="both", expand=True)

        self.lista.bind(
            "<<ListBoxSelect>>",
            self.mostrar_detalhes
        )

        self.informacoes = tk.Label(
            janela,
            text="selecione um animal para ver suas informacoes",
            font=("Arial", 11),
            bg="#eeeeee",
            justify="left"
        )
        self.informacoes.pack(pady=10)

        frame_acoes = tk.Frame(janela, bg="#eeeeee")
        frame_acoes.pack(pady=10)

        tk.Button(
            frame_acoes,
            text="alimentar",
            command=self.alimentar,
            bg="#2196f3",
            fg="white",
            width=12
        ).pack(side="left", padx=5)

        tk.Button(
            frame_acoes,
            text="emitir som",
            command=self.emitir_som,
            bg="#994a4a",
            fg="white",
            width=12
        ).pack(side="left, padx=5")



    def cadastrar(self):
        nome = self.campo_nome.get()
        idade = self.campo_idade.get()
        tipo = self.campo_animal.get()

        if nome.strip() == "" or idade.strip() == "":
            messagebox.showwarning(
                "atencao",
                "preencha todos os campos"
            )
            return

        try:
            idade = int(idade)

            if idade < 0:
                raise ValueError


        except ValueError:
            messagebox.showerror(
                "erro",
                "digite uma idade valida"
            )
            return


        if tipo == "Cachorro":
            animal = Cachorro(nome, idade)

        elif tipo == "Gato":
            animal == Gato(nome, idade)

        else:
            animal == Coelho(nome, idade)


        self.petshop.adicionar_animal(animal)

        self.atualizar_lista()

        self.campo_nome.delete(0, tk.END)
        self.campo_idade.delete(0, tk.END)

        messagebox.showinfo(
            "sucesso",
            f"{nome} foi cadastrado"
        )


    def atualizar_lista(self):

        self.lista.delete(0, tk.END)

        for animal in self.petshop.listar_animais():
            self.lista.insert(
                tk.END,
                f"{animal.nome} - {type(animal).__nome__}"
            )

    def animal_selecionado(self):

        selecao = self.lista.curselection()

        if not selecao:
            return None

        indice = selecao[0]


        return self.petshop.listar_animais()[indice]


    def mostar_detalhes(self, evento):

        animal = self.animal_selecionado()

        if animal is not None:
            self.informacoes.config(
                text=animal.apresentar()
            )

    def alimentar(self):

        animal = self.animal_selecionado()

        if animal in None:
            messagebox.showwarning(
                "atencao",
                "selecione um animal"
            )
            return

        mensagem = animal.alimentar()

        self.informacoes.config(
            text=animal.apresentar()

        )

        messagebox.showinfo("alimentacao", mensagem)


    def emitir_som(self):

        animal = self.animal_selecionado()

        if animal is None:
            messagebox.showwarning(
                "atencao",
                "selecione um animal"
            )
            return

        mensagem = animal.emitir_som()

        messagebox.showinfo("som do animal", mensagem)


        janela = tk.Tk ()


        app = Aplicativo(janela)

        janela.mainloop()      
   