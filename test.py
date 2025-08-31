import tkinter as tk 
from tkinter import ttk 

class Calculator: 
    def __init__(self, root): 
        self.root = root 
        self.root.title("Calculator | Caspian Sim") 
        self.root.geometry("400x600") 
        self.root.configure(bg="#ef32d9") 
        
        self.current_operation = "" 
        self.previous_operation = "" 
        self.operation = None 
        self.full_expression = "" 
        
        self.style = ttk.Style() 
        self.style.theme_use("clam") 
        self.style.configure("TButton", font=("Arial", 18), padding=10) 
        self.style.configure("TLabel", font=("Arial", 24), background="#ffffff") 
        
        self.create_widgets() 
        
    def create_widgets(self): 
        self.screen_frame = ttk.Frame(self.root) 
        self.screen_frame.pack(expand=True, fill="both") 
        self.previous_screen = ttk.Label( self.screen_frame, text="", anchor="e", foreground="#666666", font=("Arial", 20), padding=30 ) 
        self.previous_screen.pack(expand=True, fill="both") 
        self.current_screen = ttk.Label( self.screen_frame, text="0", anchor="e", foreground="#000000", font=("Arial", 40), padding=30 ) 
        self.current_screen.pack(expand=True, fill="both")
        self.buttons_frame = ttk.Frame(self.root) 
        self.buttons_frame.pack(expand=True, fill="both") 
        
        button_texts = [
            ("C", 1, 0, 1, 2), 
            ("←", 1, 2), 
            ("÷", 1, 3), 
            ("7", 2, 0), 
            ("8", 2, 1), 
            ("9", 2, 2), 
            ("x", 2, 3), 
            ("4", 3, 0), 
            ("5", 3, 1), 
            ("6", 3, 2), 
            ("-", 3, 3), 
            ("1", 4, 0), 
            ("2", 4, 1), 
            ("3", 4, 2), 
            ("+", 4, 3), 
            (".", 5, 0), 
            ("0", 5, 1), 
            ("=", 5, 2, 1, 2), 
        ] 
        
        for btn in button_texts: 
            text, row, col, rowspan, colspan = (btn + (1, 1))[:5] 
            button = ttk.Button( self.buttons_frame, text=text, command=lambda t=text: self.on_button_click(t), ) 
            button.grid( row=row, column=col, rowspan=rowspan, columnspan=colspan, sticky="nsew", padx=5, pady=5, ) 
            
        for i in range(6): 
            self.buttons_frame.rowconfigure(i, weight=1) 
            self.buttons_frame.columnconfigure(i, weight=1) 
            
    def on_button_click(self, char): 
        if char in "0123456789.": 
            self.show_num(char) 
        elif char in "÷x-+": 
            self.flush_operator(char) 
        elif char == "=": 
            self.compute()
        elif char == "C": 
            self.clear() 
        elif char == "←": 
            self.delete() 
            
        self.update_screen() 
        
    def show_num(self, num): 
        if num == "." and "." in self.current_operation: 
            return 
        
        self.current_operation += num 
        
    def flush_operator(self, operation):
        if self.current_operation == "":
            return

        if self.previous_operation:
            self.compute()

        self.operation = operation
        self.previous_operation = self.current_operation
        self.current_operation = ""
        self.full_expression = f"{self.format_number(self.previous_operation)} {self.operation}"
    
    def compute(self):
        if not self.current_operation or not self.previous_operation:
            return

        try:
            previous = float(self.previous_operation)
            current = float(self.current_operation)
            result = 0

            if self.operation == "+":
                result = previous + current
            elif self.operation == "-":
                result = previous - current
            elif self.operation == "x":
                result = previous * current
            elif self.operation == "÷":
                if current == 0:
                    raise ValueError("Cannot divide by zero")
                result = previous / current

            self.current_operation = str(result)
            self.previous_operation = ""
            self.operation = None
            self.full_expression += f" {self.format_number(current)}"

        except ValueError:
            self.current_operation = "Error"
            self.previous_operation = ""
            self.operation = None
            
    def clear(self): 
        self.current_operation = "" 
        self.previous_operation = "" 
        self.operation = None 
        self.full_expression = "" 
        
    def delete(self): 
        self.current_operation = self.current_operation[:-1] 
        
    def update_screen(self): 
        result = self.format_number(self.current_operation) 
        self.current_screen.config(text=result or "0") 
        
        if self.operation or self.full_expression: 
            self.previous_screen.config(text=f"{self.full_expression}") 
        else: 
            self.previous_screen.config(text="") 
        
    def format_number(self, num_str): 
        try:
            num = float(num_str) 
            if num.is_integer(): 
                return str(int(num)) 
            return str(num) 
        except ValueError: 
            return num_str 
        
if __name__ == "__main__": 
    root = tk.Tk() 
    calc = Calculator(root) 
    root.mainloop()