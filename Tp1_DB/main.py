
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from database import execute_query


root = tk.Tk()
root.title("TP1_EX3 - Gestion Bibliothèque")
root.geometry("1100x750")
root.configure(bg="#EAF2F8")


BG = "#EAF2F8"
BLUE = "#2874A6"
DARK_BLUE = "#154360"
GREEN = "#239B56"
ORANGE = "#E67E22"
PURPLE = "#7D3C98"
WHITE = "#FFFFFF"

title = tk.Label(
    root,
    text="GESTION DE BIBLIOTHEQUE",
    font=("Arial", 22, "bold"),
    bg=DARK_BLUE,
    fg=WHITE,
    pady=18
)
title.pack(fill="x")


subtitle = tk.Label(
    root,
    text="Projet SQL - TP1_EX3",
    font=("Arial", 12),
    bg=BG,
    fg=DARK_BLUE
)
subtitle.pack(pady=10)


def display_result(query, params=None):

    for item in tree.get_children():
        tree.delete(item)

    tree["columns"] = ()

    columns, rows = execute_query(query, params)

    if columns is None:
        messagebox.showerror("Erreur SQL", str(rows))
        return

    if not columns:
        messagebox.showinfo(
            "Information",
            "Opération exécutée avec succès."
        )
        return

    tree["columns"] = columns

    for col in columns:
        tree.heading(col, text=col)
        tree.column(
            col,
            width=140,
            anchor="center"
        )

    for row in rows:
        tree.insert("", "end", values=list(row))



def show_adherent():
    display_result("SELECT * FROM ADHERENT")


def show_livre():
    display_result("SELECT * FROM LIVRE")


def show_emprunt():
    display_result("SELECT * FROM EMPRUNT")


def q1():
    query = """
    SELECT l.id_livre,l.titre
    FROM LIVRE l
    LEFT JOIN EMPRUNT e ON e.id_livre = l.id_livre
    WHERE e.date_emprunt IS NULL;
    """
    display_result(query)


def q2():
    query = """
    SELECT 
        a.id_adh,
        a.nom,
        a.prenom,
        COUNT(e.id_adh) AS total_emprunts
    FROM ADHERENT a
    LEFT JOIN EMPRUNT e ON e.id_adh = a.id_adh
    GROUP BY a.id_adh,a.nom,a.prenom
    """
    display_result(query)


def q3():
    query = """
    SELECT 
        a.id_adh,
        a.nom,
        a.prenom,
        COUNT(*) AS total_emprunts
    FROM ADHERENT a
    INNER JOIN EMPRUNT e ON a.id_adh = e.id_adh
    GROUP BY a.id_adh, a.nom, a.prenom
    HAVING COUNT(*) >= 3
    """
    display_result(query)


def q4():
    query = """
    SELECT 
        l.id_livre,
        l.titre,
        a.nom,
        a.prenom,
        e.date_emprunt
    FROM EMPRUNT e
    INNER JOIN LIVRE l ON e.id_livre = l.id_livre
    INNER JOIN ADHERENT a ON e.id_adh = a.id_adh
    WHERE e.date_retour IS NULL
    """
    display_result(query)


def q5():
    query = """
    SELECT 
        l.categorie,
        COUNT(*) AS nombre_emprunts
    FROM EMPRUNT e
    INNER JOIN LIVRE l ON e.id_livre = l.id_livre
    GROUP BY l.categorie
    HAVING COUNT(*) >= ALL (
        SELECT COUNT(*)
        FROM EMPRUNT e2
        INNER JOIN LIVRE l2 ON e2.id_livre = l2.id_livre
        GROUP BY l2.categorie
    )
    """
    display_result(query)


def q6():
    query = """
    SELECT 
        a.id_adh, 
        a.nom, 
        a.prenom, 
        COUNT(DISTINCT l.categorie) AS nombre_categories
    FROM ADHERENT a
    INNER JOIN EMPRUNT e ON a.id_adh = e.id_adh
    INNER JOIN LIVRE l ON e.id_livre = l.id_livre
    GROUP BY a.id_adh, a.nom, a.prenom
    HAVING COUNT(DISTINCT l.categorie) >= 3
    """
    display_result(query)


def q7():
    query = """
    SELECT 
        a.id_adh, 
        a.nom, 
        a.prenom, 
        COUNT(*) AS total_emprunts
    FROM ADHERENT a
    INNER JOIN EMPRUNT e ON a.id_adh = e.id_adh
    GROUP BY a.id_adh, a.nom, a.prenom
    HAVING COUNT(*) >= ALL (
        SELECT COUNT(*)
        FROM EMPRUNT
        GROUP BY id_adh
    )
    """
    display_result(query)


def view_books():
    query = "SELECT * FROM LIVRES_EMPRUNTES"
    display_result(query)


def procedure_books():

    categorie = simpledialog.askstring(
        "DISPLAY_LIVRE",
        "Entrer la catégorie :"
    )

    if categorie:
        query = "EXEC DISPLAY_LIVRE @categorie = ?"
        display_result(query, (categorie,))


def test_trigger():

    query = """
    INSERT INTO EMPRUNT
    (id_adh, id_livre, date_emprunt, date_retour)
    VALUES (1, 1, '2026-12-31', NULL)
    """

    columns, rows = execute_query(query)

    if columns is None:
        messagebox.showwarning(
            "CHECK_DATE",
            "Le trigger a rejeté l'insertion.\n"
            "Détail : " + str(rows)
        )
    else:
        messagebox.showinfo(
            "CHECK_DATE",
            "Insertion exécutée."
        )



buttons_frame = tk.Frame(root, bg=BG)
buttons_frame.pack(pady=12)


def create_button(parent, text, command, color):

    btn = tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=DARK_BLUE,
        activeforeground=WHITE,
        font=("Arial", 10, "bold"),
        width=25,
        height=2,
        relief="flat",
        cursor="hand2"
    )

    return btn


tables_label = tk.Label(
    buttons_frame,
    text="AFFICHAGE DES TABLES",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=DARK_BLUE
)
tables_label.grid(row=0, column=0, columnspan=3, pady=8)


table_buttons = [
    ("ADHERENT", show_adherent, BLUE),
    ("LIVRE", show_livre, GREEN),
    ("EMPRUNT", show_emprunt, PURPLE)
]

for i, (text, command, color) in enumerate(table_buttons):

    create_button(
        buttons_frame, text, command, color
    ).grid(row=1, column=i, padx=6, pady=5)


questions_label = tk.Label(
    buttons_frame,
    text="QUESTIONS SQL",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=DARK_BLUE
)
questions_label.grid(row=2, column=0, columnspan=3, pady=8)


questions = [
    ("Q1 - Livres jamais empruntés", q1),
    ("Q2 - Total des emprunts", q2),
    ("Q3 - Au moins 3 emprunts", q3),
    ("Q4 - Livres non rendus", q4),
    ("Q5 - Catégorie principale", q5),
    ("Q6 - Catégories différentes", q6),
    ("Q7 - Maximum emprunts", q7)
]

for i, (text, command) in enumerate(questions):

    create_button(
        buttons_frame, text, command, BLUE
    ).grid(
        row=3 + i // 3,
        column=i % 3,
        padx=6,
        pady=5
    )


other_label = tk.Label(
    buttons_frame,
    text="VIEW - PROCEDURE - TRIGGER",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=DARK_BLUE
)
other_label.grid(row=6, column=0, columnspan=3, pady=8)


other_buttons = [
    ("VIEW", view_books, GREEN),
    ("PROCEDURE", procedure_books, ORANGE),
    ("TRIGGER", test_trigger, PURPLE)
]

for i, (text, command, color) in enumerate(other_buttons):

    create_button(
        buttons_frame, text, command, color
    ).grid(row=7, column=i, padx=6, pady=5)


result_label = tk.Label(
    root,
    text="RESULTATS",
    font=("Arial", 14, "bold"),
    bg=DARK_BLUE,
    fg=WHITE,
    pady=8
)
result_label.pack(fill="x", padx=20, pady=(10, 0))


table_frame = tk.Frame(root, bg=WHITE)
table_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 15)
)


tree = ttk.Treeview(
    table_frame,
    show="headings"
)

scroll_y = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

scroll_x = ttk.Scrollbar(
    table_frame,
    orient="horizontal",
    command=tree.xview
)

tree.configure(
    yscrollcommand=scroll_y.set,
    xscrollcommand=scroll_x.set
)

tree.grid(row=0, column=0, sticky="nsew")
scroll_y.grid(row=0, column=1, sticky="ns")
scroll_x.grid(row=1, column=0, sticky="ew")

table_frame.rowconfigure(0, weight=1)
table_frame.columnconfigure(0, weight=1)

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground="#2C3E50",
    rowheight=28,
    fieldbackground=WHITE,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=BLUE,
    foreground=WHITE,
    font=("Arial", 10, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[("selected", "#85C1E9")],
    foreground=[("selected", DARK_BLUE)]
)


root.mainloop()
