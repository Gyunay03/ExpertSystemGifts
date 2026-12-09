import tkinter as tk
from tkinter import messagebox, simpledialog
from expert_system_logic import ExpertSystem

class GiftExpertGUI:
    def __init__(self, root, root_tree):
        self.root = root
        self.root.title("Експертна система за избор на подарък за рожден ден")
        self.root.geometry("550x350")
        self.root.config(bg="#f7f9fa")

        self.root_tree = root_tree
        self.current_node = root_tree

        # Променливи за проследяване при самообучение
        self.last_parent = None
        self.last_is_yes = None
        self.mode = "question"
        self.pending_guess = None

        self.title_label = tk.Label(root, text="Съветник за подаръци", font=("Arial", 14, "bold"), bg="#f7f9fa", fg="#2c3e50")
        self.title_label.pack(pady=15)

        # Поле за извеждане на въпросите/предположенията
        self.question_frame = tk.Frame(root, bg="white", bd=2, relief=tk.GROOVE)
        self.question_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        self.question_label = tk.Label(self.question_frame, text="", font=("Arial", 12),
                                       bg="white", fg="#34495e", wraplength=480, justify="center")
        self.question_label.pack(padx=20, pady=20, expand=True)

        # Рамка за бутоните
        self.btn_frame = tk.Frame(root, bg="#f7f9fa")
        self.btn_frame.pack(pady=20)

        self.btn_yes = tk.Button(self.btn_frame, text="Да", font=("Arial", 11, "bold"),
                                 bg="#27ae60", fg="white", width=12, height=2, relief=tk.FLAT,
                                 command=self.on_yes)
        self.btn_yes.grid(row=0, column=0, padx=15)

        self.btn_no = tk.Button(self.btn_frame, text="Не", font=("Arial", 11, "bold"),
                                 bg="#c0392b", fg="white", width=12, height=2, relief=tk.FLAT,
                                 command=self.on_no)
        self.btn_no.grid(row=0, column=1, padx=15)

        # Стартиране с първия въпрос
        self.update_display()

    def update_display(self):
        """Актуализира текста на екрана спрямо текущото състояние"""
        if self.mode == "question":
            self.question_label.config(text=self.current_node.question)
        elif self.mode == "guess":
            self.question_label.config(text=f"Дали Вашата идея не е:\n\n {self.pending_guess}")

    def on_yes(self):
        """Реакция при натискане на бутон Да"""
        if self.mode == "question":
            self.last_parent = self.current_node
            self.last_is_yes = True
            next_node = self.current_node.yes_node

            if isinstance(next_node, ExpertSystem):
                self.current_node = next_node
                self.update_display()
            else:
                self.pending_guess = next_node
                self.mode = "guess"
                self.update_display()
        
        elif self.mode == "guess":
            self.question_label.config(text="Ура! Радвам се, че успях да помогна!")
            self.mode = "success"
            
            self.root.after(2000, self.reset_system) 

    def on_no(self):
        """Реакция при натискане на бутон Не"""
        if self.mode == "question":
            self.last_parent = self.current_node
            self.last_is_yes = False
            next_node = self.current_node.no_node

            if isinstance(next_node, ExpertSystem):
                self.current_node = next_node
                self.update_display()
            else:
                self.pending_guess = next_node
                self.mode = "guess"
                self.update_display()
        elif self.mode == "guess":
            self.start_learning_process(self.pending_guess)

    def start_learning_process(self, wrong_guess):
        """Интерактивно добавяне на нов въпрос при грешка на системата"""
        suggestion = simpledialog.askstring("Самообучение", "Не успях да позная. Какъв трябваше да бъде подаръкът?")
        if not suggestion:
            self.reset_system()
            return
        
        new_question = simpledialog.askstring("Самообучение", f"Въведете въпрос, който да отличава '{wrong_guess}' от '{suggestion}': ")
        if not new_question:
            self.reset_system()
            return

        answer = messagebox.askyesno("Самообучение", f"Ако се мисли за подарък '{suggestion}', отговорът на този въпрос 'Да' или 'Не' ще бъде?")
        if answer:
            new_node = ExpertSystem(new_question, suggestion, wrong_guess)
        else:
            new_node = ExpertSystem(new_question, wrong_guess, suggestion)

        # Замяна на възела в дървото
        if self.last_is_yes:
            self.last_parent.yes_node = new_node
        else:
            self.last_parent.no_node = new_node

        messagebox.showinfo("База от знания", "Благодаря! Базата от знания се обогати успешно.")
        self.reset_system()

    def reset_system(self):
        """Връща системата в начално състояние за нов избор"""
        self.current_node = self.root_tree
        self.mode = "question"
        self.update_display()

if __name__ == "__main__":
    gift_flowers = "Купете ѝ цветя."
    gift_roses = "Купете ѝ букет с рози."
    gift_orhidei = "Купете ѝ букет с орхидеи."
    gift_jewellery = "Купете ѝ бижута (пръстен, колие, обеци, гривни)."
    gift_winter_accessories_woman = "Купете ѝ зимни аксесоари (шал, шапка и/или ръкавици)."
    gift_holiday_woman = "Подарете ѝ почивка за няколко дни."
    gift_cinema_woman = "Подарете ѝ билет за кино."
    gift_animal = "Купете ѝ домашен любимец."
    gift_book_woman = "Купете ѝ книга."
    gift_perfume_woman = "Купете ѝ парфюм."
    gift_vaucher_woman = "Купете ѝ ваучер за пазаруване."
    gift_toy_girl = "Купете ѝ детска играчка (кукла)."
    gift_clothes_girl = "Купете ѝ дрехи."
    
    gift_man_perfume = "Купете му парфюм."
    gift_car = "Купете му автомобил."
    gift_watch = "Купете му часовник."
    gift_book_man = "Купете му книга."
    gift_holday_man = "Подарете му почивка за няколко дни."
    gift_cinema_man = "Подарете му билет за кино."
    gift_vaucher_man = "Подарете му ваучер за пазаруване."
    gift_winter_accessories_man = "Купете му зимни аксесоари (шал, шапка и/или ръкавици)."
    gift_toy_boy = "Купете му детска играчка (кола/камион)."
    gift_school_bag_boy = "Купете му раница."

    gift_card = "Направете картичка."
    gift_flowers_from_garden = "Наберете цветя от градината."

    gift_user_suggestion = "Предложете Ваша идея."

    # семантични връзки
    # Въпрос "Работи ли?", отговор "Да"
    # Въпрос "Омъжена ли е?", отговор "Да"
    branch_winter_accessories_woman = ExpertSystem(question="Има ли нужда от зимни аксесоари?", yes=gift_winter_accessories_woman, no=gift_user_suggestion)
    branch_loves_jewellery = ExpertSystem(question="Обича ли бижута?", yes=gift_jewellery, no=branch_winter_accessories_woman)
    branch_orhidei = ExpertSystem(question="Обича ли орхидеи?", yes=gift_orhidei, no=branch_loves_jewellery)
    branch_rose = ExpertSystem(question="Обича ли рози?", yes=gift_roses, no=branch_orhidei)
    branch_flowers = ExpertSystem(question="Обича ли стайни цветя?", yes=gift_flowers, no=branch_rose)

    # Въпрос "Омъжена ли е?", отговор "Не"
    branch_animals_woman = ExpertSystem(question="Харесва ли животните?", yes=gift_animal, no=gift_user_suggestion)
    branch_perfume_woman = ExpertSystem(question="Харесва ли парфюмите?", yes=gift_perfume_woman, no=branch_animals_woman)
    branch_jewellery = ExpertSystem(question="Обича ли бижута?", yes=gift_jewellery, no=branch_perfume_woman)
    branch_loves_roses = ExpertSystem(question="Обича ли рози?", yes=gift_roses, no=branch_jewellery)
    branch_flowers_home = ExpertSystem(question="Обича ли цветя?", yes=branch_loves_roses, no=branch_winter_accessories_woman)
    branch_loves_films = ExpertSystem(question="Обича ли да гледа филми?", yes=gift_cinema_woman, no=branch_flowers_home)
    branch_loves_travelling = ExpertSystem(question="Обича ли да пътува?", yes=gift_holiday_woman, no=branch_loves_films)
    branch_is_married_woman = ExpertSystem(question="Омъжена ли е?", yes=branch_flowers, no=branch_loves_travelling)

    # Въпрос "Работи ли?", отговор "Не"
    branch_likes_films_girl = ExpertSystem(question="Обича ли да гледа филми?", yes=gift_cinema_woman, no=gift_vaucher_woman)
    branch_loves_books_girl = ExpertSystem(question="Обича ли да чете книги?", yes=gift_book_woman, no=branch_likes_films_girl)
    branch_playing_toys_girl = ExpertSystem(question="Обича ли да си играе с кукли?", yes=gift_toy_girl, no=gift_clothes_girl)
    branch_is_studying_girl = ExpertSystem(question="Учи ли?", yes=branch_loves_books_girl, no=branch_playing_toys_girl)
    branch_is_working_woman = ExpertSystem(question="Работи ли?", yes=branch_is_married_woman, no=branch_is_studying_girl)

    # Въпрос "Възрастната жена обича ли стайни цветя?"
    branch_loves_films_adult_woman = ExpertSystem(question="Обича ли да гледа филми?", yes=gift_cinema_woman, no=gift_vaucher_woman)
    branch_loves_reading_adult_woman = ExpertSystem(question="Обича ли да чете книги?", yes=gift_book_woman, no=branch_loves_films_adult_woman) 
    branch_wears_winter_set_adult_woman = ExpertSystem(question="Харесва ли да носи шалове или други зимни аксесоари?", yes=gift_winter_accessories_woman, no=branch_loves_reading_adult_woman)
    branch_flowers_home_adult_woman = ExpertSystem(question="Възрастната жена обича ли стайните цветя?", yes=gift_flowers, no=branch_wears_winter_set_adult_woman)
    branch_young_woman_or_not = ExpertSystem(question="За млада жена ли се отнася?", yes=branch_is_working_woman, no=branch_flowers_home_adult_woman)

    # Мъж
    branch_likes_cars = ExpertSystem(question="Харесва ли автомобилите?", yes=gift_car, no=gift_watch)
    branch_is_married_man = ExpertSystem(question="Женен ли е?", yes=gift_man_perfume, no=branch_likes_cars)
    branch_watching_films_young_man = ExpertSystem(question="Обича ли да гледа филми?", yes=gift_cinema_man, no=gift_vaucher_man)
    branch_reading_books_young_man = ExpertSystem(question="Обича ли да чете книги?", yes=gift_book_man, no=branch_watching_films_young_man)
    branch_playing_toys_boy = ExpertSystem(question="Обича ли да си играе с колички?", yes=gift_toy_boy, no=gift_school_bag_boy)
    branch_is_studying_boy = ExpertSystem(question="Учи ли?", yes=branch_reading_books_young_man, no=branch_playing_toys_boy)
    branch_is_working_man = ExpertSystem(question="Работи ли?", yes=branch_is_married_man, no=branch_is_studying_boy)

    # Възрастен мъж
    branch_films_adult_man = ExpertSystem(question="Обича ли да гледа филми?", yes=gift_cinema_man, no=gift_winter_accessories_man)
    branch_travelling_adult_man = ExpertSystem(question="Обича ли да пътува?", yes=gift_holday_man, no=branch_films_adult_man)
    branch_books_adult_man = ExpertSystem(question="Обича ли да чете книги?", yes=gift_book_man, no=branch_travelling_adult_man)
    branch_is_young_man_or_not = ExpertSystem(question="За млад мъж ли е предназначен?", yes=branch_is_working_man, no=branch_books_adult_man)

    # Подаръкът за жена ли е предназначен?
    branch_gift_for_woman_or_not = ExpertSystem(question="Подаръкът за жена ли е предназначен?", yes=branch_young_woman_or_not, no=branch_is_young_man_or_not)

    branch_hand_make = ExpertSystem(question="Искате ли да направите нещо ръчно?", yes=gift_card, no=gift_flowers_from_garden)

    # Първи въпрос
    root_tree = ExpertSystem(question="Имате ли намерение да купите подарък?", yes=branch_gift_for_woman_or_not, no=branch_hand_make)

    root = tk.Tk()
    app = GiftExpertGUI(root, root_tree)
    root.mainloop()