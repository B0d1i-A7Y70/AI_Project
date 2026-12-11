"""
Machine Failure Predictor - GUI
Loads the saved best model (models/best_model.joblib), shows one input for each
feature and a Predict button that shows the predicted class.

Run:  python gui.py
"""
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent / "models" / "best_model.joblib"

# Example machines taken from the dataset, so the user can try the GUI quickly.
EXAMPLES = {
    "Normal machine": {"Air temperature [K]": 298.1, "Process temperature [K]": 308.6,
                       "Rotational speed [rpm]": 1551, "Torque [Nm]": 42.8, "Tool wear [min]": 0},
    "Failing machine": {"Air temperature [K]": 298.9, "Process temperature [K]": 310.2,
                        "Rotational speed [rpm]": 2737, "Torque [Nm]": 8.8, "Tool wear [min]": 142},
}


class App(tk.Tk):
    def __init__(self, bundle):
        super().__init__()
        self.model = bundle["model"]
        self.features = bundle["features"]
        self.class_names = bundle["class_names"]
        stats = bundle["feature_stats"]

        self.title("Machine Failure Predictor")
        self.resizable(False, False)
        self.configure(padx=20, pady=16)

        ttk.Label(self, text="Machine Failure Predictor",
                  font=("Segoe UI", 16, "bold")).grid(row=0, column=0, columnspan=3, pady=(0, 2))
        ttk.Label(self, text=f"Model: {bundle['model_name']}   |   enter the sensor readings, then press Predict",
                  foreground="#555").grid(row=0 + 1, column=0, columnspan=3, pady=(0, 12))

        self.entries = {}
        for i, feat in enumerate(self.features, start=2):
            ttk.Label(self, text=feat).grid(row=i, column=0, sticky="w", pady=4)
            entry = ttk.Entry(self, width=14, justify="center")
            entry.insert(0, self._fmt(stats[feat]["50%"]))
            entry.grid(row=i, column=1, padx=10, pady=4)
            ttk.Label(self, text=f"range {self._fmt(stats[feat]['min'])} - {self._fmt(stats[feat]['max'])}",
                      foreground="#777").grid(row=i, column=2, sticky="w")
            self.entries[feat] = entry

        row = len(self.features) + 2
        buttons = ttk.Frame(self)
        buttons.grid(row=row, column=0, columnspan=3, pady=(12, 8))
        for name in EXAMPLES:
            ttk.Button(buttons, text=f"Load: {name}",
                       command=lambda n=name: self.load_example(n)).pack(side="left", padx=4)

        style = ttk.Style(self)
        style.configure("Predict.TButton", font=("Segoe UI", 12, "bold"), padding=8)
        ttk.Button(self, text="Predict", style="Predict.TButton",
                   command=self.predict).grid(row=row + 1, column=0, columnspan=3, sticky="ew", pady=6)

        self.result = tk.Label(self, text="Prediction will appear here", font=("Segoe UI", 14, "bold"),
                               bg="#eeeeee", fg="#333", width=36, height=2)
        self.result.grid(row=row + 2, column=0, columnspan=3, pady=(6, 0))
        self.proba = ttk.Label(self, text="", foreground="#555")
        self.proba.grid(row=row + 3, column=0, columnspan=3, pady=(4, 0))

        self.bind("<Return>", lambda _e: self.predict())

    @staticmethod
    def _fmt(value):
        return str(int(value)) if float(value).is_integer() else f"{value:.1f}"

    def load_example(self, name):
        for feat, value in EXAMPLES[name].items():
            self.entries[feat].delete(0, tk.END)
            self.entries[feat].insert(0, str(value))
        self.predict()

    def predict(self):
        values = {}
        for feat, entry in self.entries.items():
            text = entry.get().strip()
            try:
                values[feat] = float(text)
            except ValueError:
                messagebox.showerror("Wrong input", f'"{feat}" must be a number (you wrote: "{text}").')
                entry.focus_set()
                return

        row = pd.DataFrame([values], columns=self.features)
        label = int(self.model.predict(row)[0])
        p_fail = float(self.model.predict_proba(row)[0][1])

        if label == 1:
            self.result.config(text=f"Predicted class: {self.class_names[1]}\nStop and check the machine!",
                               bg="#f8d7da", fg="#842029")
        else:
            self.result.config(text=f"Predicted class: {self.class_names[0]}\nMachine is working normally",
                               bg="#d1e7dd", fg="#0f5132")
        self.proba.config(text=f"Failure probability: {p_fail:.0%}")


def main():
    if not MODEL_PATH.exists():
        root = tk.Tk(); root.withdraw()
        messagebox.showerror("Model not found",
                             f"Could not find {MODEL_PATH}.\nRun ML_Project.ipynb first to create it.")
        return
    try:
        bundle = joblib.load(MODEL_PATH)
    except Exception as err:  # usually: the model was saved with another scikit-learn version  # noqa: BLE001
        root = tk.Tk(); root.withdraw()
        messagebox.showerror("Could not load the model",
                             f"{err}\n\nOpen ML_Project.ipynb, choose the same Python, press 'Run All' "
                             "to save the model again, then run gui.py again.")
        return
    App(bundle).mainloop()


if __name__ == "__main__":
    main()
