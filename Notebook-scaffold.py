import sys
import customtkinter

title = "Your Notebook"

#App
class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("Your Notebook")
        self.geometry("540x540")

        self.titlebox = customtkinter.CTkLabel(self, text = title, font = ("Ariel", 32))
        self.titlebox.grid(row = 0, column = 0, padx = 20, pady = 20, sticky = "n")

        self.open_button = customtkinter.CTkButton(self, text="Open Notebook", command = self.note_book_page)
        self.open_button.grid(row = 1, column = 0, padx = 20, pady = 20, sticky = "n")
        self.open_button.bind("<Return>", self.note_book_page)

        self.written_page = customtkinter.CTkLabel(self, text="")
        self.written_page.grid(row = 3, column = 0, padx = 20, pady= 20, sticky = "ew")

    def note_book_page(self):
        self.entry = customtkinter.CTkEntry(self, placeholder_text="Begin writing")
        self.entry.grid(row = 2, column = 0, padx = 20, pady = 10, sticky = "ew")

        page = self.entry.get()
        if page:
            self.written_page.configure(text = f"You wrote:\n{page}")

app = App()
app.mainloop()






















# Intro screen

def mainMenu():
    print("--------------------------------")
    print(f"{title:^32}")
    print("--------------------------------")
    print()
    option_1_text = "Open Notebook"
    option_2_text = "Settings"
    option_3_text = "Exit"
    print(f"1:{option_1_text:^30}")
    print(f"2:{option_2_text:^30}")
    print(f"3:{option_3_text:^30}")

    user_option = input("Choose an option: ")
    while user_option != "1" and user_option != "2" and user_option != "3":
        print("Invalid option, choose 1, 2 or 3. If you wish to exit press 3.")
        user_option = input("Choose an option: ")

    match user_option:
        case "1":
            print("You are now in your notebook.")
            new_option = input("To go back to the main menu, press 4: ")
            if new_option == "4":
                mainMenu()

        case "2":
            print("You are now in settings.")
            new_option = input("To go back to the main menu, press 4: ")
            if new_option == "4":
                mainMenu()
            
        case "3":
            print("Thank you for using this program. The program will now close.")
            sys.exit()



