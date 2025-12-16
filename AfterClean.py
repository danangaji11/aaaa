import tkinter as tk
from abc import ABC, abstractmethod
import math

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
# BASE ENGINE (DRY)
# =========================
class BaseCalculatorEngine(IInput, IEvaluator, IClearable):
    def __init__(self):
        self._expression = ""

    def add(self, char: str) -> str:
        self._expression += char
        return self._expression

    def clear(self) -> str:
        self._expression = ""
        return ""

# =========================
# BASIC CALCULATOR ENGINE
# =========================
class CalculatorEngine(BaseCalculatorEngine):
    def calculate(self) -> str:
        try:
            self._expression = str(eval(self._expression))
            return self._expression
        except (SyntaxError, ZeroDivisionError):
            self.clear()
            return "Error"

# =========================
# SCIENTIFIC CALCULATOR ENGINE (OCP + LSP)
# =========================
class ScientificCalculatorEngine(BaseCalculatorEngine):
    def calculate(self) -> str:
        try:
            allowed_context = {
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "log": math.log,
                "pi": math.pi,
                "e": math.e
            }
            self._expression = str(
                eval(self._expression, {"__builtins__": {}}, allowed_context)
            )
            return self._expression
        except (SyntaxError, ZeroDivisionError, NameError):
            self.clear()
            return "Error"

# =========================
# UI (Single Responsibility)
# =========================
class CalculatorUI(tk.Tk):
    BUTTONS = [
        "7", "8", "9", "/",
        "4", "5", "6", "*",
        "1", "2", "3", "-",
        "0", ".", "=", "+",
        "C"
    ]

    def __init__(self, input_service: IInput, evaluator: IEvaluator, clearer: IClearable):
        super().__init__()
        self._input = input_service
        self._evaluator = evaluator
        self._clearer = clearer

        self._setup_window()
        self._create_widgets()

    def _setup_window(self):
        self.title("Calculator")
        self.geometry("400x600")
        self.resizable(False, False)

    def _create_widgets(self):
        self._create_display()
        self._create_buttons()

    def _create_display(self):
        self.display = tk.Entry(self, font=("Arial", 24), justify="right")
        self.display.pack(expand=True, fill="both", padx=10, pady=10)

    def _create_buttons(self):
        frame = tk.Frame(self)
        frame.pack(expand=True, fill="both")

        row = col = 0
        for text in self.BUTTONS:
            tk.Button(
                frame,
                text=text,
                font=("Arial", 18),
                command=lambda t=text: self._handle_click(t)
            ).grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

            col = (col + 1) % 4
            row += col == 0

        for i in range(5):
            frame.rowconfigure(i, weight=1)
            frame.columnconfigure(i, weight=1)

    def _handle_click(self, char: str):
        if char == "=":
            self._update_display(self._evaluator.calculate())
        elif char == "C":
            self._update_display(self._clearer.clear())
        else:
            self._update_display(self._input.add(char))

    def _update_display(self, value: str):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, value)

# =========================
# APPLICATION ENTRY POINT
# =========================
if __name__ == "__main__":
    # Bisa ganti engine tanpa mengubah UI → LSP + OCP
    # engine = CalculatorEngine()            # Basic calculator
    engine = ScientificCalculatorEngine()   # Scientific calculator

    app = CalculatorUI(
        input_service=engine,
        evaluator=engine,
        clearer=engine
    )

    app.mainloop()
