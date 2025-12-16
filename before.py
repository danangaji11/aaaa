import tkinter as tk
from abc import ABC, abstractmethod

# =========================
# INTERFACES (ISP)
# =========================
class IInput(ABC):
    @abstractmethod
    def add(self, char: str) -> str:
        pass
class IEvaluator(ABC):
    @abstractmethod
    def calculate(self) -> str:
        pass
class IClearable(ABC):
    @abstractmethod
    def clear(self) -> str:
        pass

# =========================
# LOGIC (Single Responsibility: Calculation)
# =========================
class CalculatorEngine(IInput, IEvaluator, IClearable):
    def _init_(self):
        self.equation = ""

    def add(self, char):
        self.equation += str(char)
        return self.equation

    def calculate(self):
        try:
            self.equation = str(eval(self.equation))
            return self.equation
        except:
            self.clear()
            return "Error"

    def clear(self):
        self.equation = ""
        return ""

# =========================
# OCP: Menambah fitur baru
# =========================
import math
class ScientificCalculatorEngine(IInput, IEvaluator, IClearable):
    def __init__(self):
        self.equation = ""

    def add(self, char: str) -> str:
        self.equation += char
        return self.equation

    def calculate(self) -> str:
        try:
            # Environment aman untuk eval
            allowed = {
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "log": math.log,
                "pi": math.pi,
                "e": math.e
            }
            self.equation = str(eval(self.equation, {"__builtins__": {}}, allowed))
            return self.equation
        except Exception:
            self.clear()
            return "Error"

    def clear(self) -> str:
        self.equation = ""
        return ""


# =========================
# UI (Single Responsibility: Interface)
# =========================
class CalculatorUI(tk.Tk):
    def _init_(
        self,
        input_service: IInput,
        evaluator: IEvaluator,
        clearer: IClearable
    ):
        super()._init_()

        # Dependency Injection (DIP)
        self.input_service = input_service
        self.evaluator = evaluator
        self.clearer = clearer

        self.title("Calculator (ISP + SOLID)")
        self.geometry("400x600")
        self.resizable(0, 0)

        self.create_widgets()

    def create_widgets(self):
        # Display
        self.display = tk.Entry(
            self,
            font=("Arial", 24),
            justify="right",
            borderwidth=2,
            relief="ridge"
        )
        self.display.pack(expand=True, fill="both", padx=10, pady=10)

        # Button frame
        frame = tk.Frame(self)
        frame.pack(expand=True, fill="both")

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "=", "+",
            "C"
        ]

        row = col = 0
        for text in buttons:
            btn = tk.Button(
                frame,
                text=text,
                font=("Arial", 18),
                command=lambda t=text: self.on_click(t)
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

            col += 1
            if col > 3:
                col = 0
                row += 1

        for i in range(5):
            frame.rowconfigure(i, weight=1)
            frame.columnconfigure(i, weight=1)

    def on_click(self, char):
        if char == "=":
            result = self.evaluator.calculate()
            self.update_display(result)
        elif char == "C":
            self.update_display(self.clearer.clear())
        else:
            self.update_display(self.input_service.add(char))

    def update_display(self, value):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, value)


# =========================
# APPLICATION ENTRY POINT
# =========================

if _name_ == "_main_":
    # engine = CalculatorEngine()
    # app = CalculatorUI(
    #     input_service=engine,
    #     evaluator=engine,
    #     clearer=engine
    # )
    
    # =========================
    # LSP: Bisa mengganti engine tanpa merusak UI atau menyebabkan error
    # =========================
    engine2 = ScientificCalculatorEngine()
    app = CalculatorUI(
        input_service=engine2,
        evaluator=engine2,
        clearer=engine2
    )
   

    app.mainloop()