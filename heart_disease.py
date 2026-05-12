import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

try:
    df = pd.read_csv('heart.csv')
    X = df.drop('target', axis=1)
    y = df['target']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    accuracy = accuracy_score(y_test, model.predict(X_test))
except FileNotFoundError:
    messagebox.showerror("Error", "heart.csv not found!")
    exit()

def predict_medicine():
    try:
        input_data = [
            float(ent_age.get()),
            float(var_sex.get()),
            float(var_cp.get()),
            float(ent_trestbps.get()),
            float(ent_chol.get()),
            float(var_fbs.get()),
            float(var_restecg.get()),
            float(ent_thalach.get()),
            float(var_exang.get()),
            float(ent_oldpeak.get()),
            float(var_slope.get()),
            float(var_ca.get()),
            float(var_thal.get())
        ]
        
        input_df = pd.DataFrame([input_data], columns=X.columns)
        prediction = model.predict(input_df)[0]
        
        medicines = []
        if prediction == 1:
            result_text = "Heart Disease Detected"
            result_color = "red"
            medicines.append("Aspirin (Low Dose)")
            
            if float(ent_trestbps.get()) > 140:
                medicines.append("ACE Inhibitors (Lisinopril)")
            if float(ent_chol.get()) > 200:
                medicines.append("Statins (Atorvastatin)")
            if float(var_cp.get()) > 0:
                medicines.append("Nitroglycerin (for Chest Pain)")
        else:
            result_text = "Heart is Healthy"
            result_color = "green"
            medicines.append("No medication required.")

        lbl_result.config(text=result_text, fg=result_color)
        lbl_meds.config(text="Suggested Medicine: \n" + "\n".join(medicines))
        
    except ValueError:
        messagebox.showwarning("Input Error", "Please enter valid numerical values.")

root = tk.Tk()
root.title("Heart Disease & Medicine Predictor")
root.geometry("500x750")
root.configure(bg="#f0f0f0")

tk.Label(root, text="Heart Disease Predictor", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)
tk.Label(root, text=f"Accuracy: {accuracy*100:.2f}%", font=("Arial", 10), bg="#f0f0f0").pack()

main_frame = tk.Frame(root, bg="#f0f0f0")
main_frame.pack(fill=tk.BOTH, expand=1, padx=20)

def create_input(label, row):
    tk.Label(main_frame, text=label, bg="#f0f0f0").grid(row=row, column=0, sticky="w", pady=5)
    ent = tk.Entry(main_frame)
    ent.grid(row=row, column=1, pady=5, padx=10)
    return ent

ent_age = create_input("Age:", 0)
var_sex = tk.IntVar(value=1)
tk.Label(main_frame, text="Sex:", bg="#f0f0f0").grid(row=1, column=0, sticky="w")
tk.Radiobutton(main_frame, text="Male", variable=var_sex, value=1, bg="#f0f0f0").grid(row=1, column=1, sticky="w")
tk.Radiobutton(main_frame, text="Female", variable=var_sex, value=0, bg="#f0f0f0").grid(row=1, column=1, sticky="e")

tk.Label(main_frame, text="Chest Pain Type:", bg="#f0f0f0").grid(row=2, column=0, sticky="w")
var_cp = tk.IntVar(value=0)
ttk.OptionMenu(main_frame, var_cp, 0, 1, 2, 3).grid(row=2, column=1, sticky="ew")

ent_trestbps = create_input("Resting BP:", 3)
ent_chol = create_input("Cholesterol:", 4)

tk.Label(main_frame, text="Fasting BS > 120:", bg="#f0f0f0").grid(row=5, column=0, sticky="w")
var_fbs = tk.IntVar(value=0)
tk.Checkbutton(main_frame, text="Yes", variable=var_fbs, bg="#f0f0f0").grid(row=5, column=1, sticky="w")

tk.Label(main_frame, text="Resting ECG (0-2):", bg="#f0f0f0").grid(row=6, column=0, sticky="w")
var_restecg = tk.IntVar(value=0)
ttk.OptionMenu(main_frame, var_restecg, 0, 1, 2).grid(row=6, column=1, sticky="ew")

ent_thalach = create_input("Max Heart Rate:", 7)

tk.Label(main_frame, text="Exercise Angina:", bg="#f0f0f0").grid(row=8, column=0, sticky="w")
var_exang = tk.IntVar(value=0)
tk.Checkbutton(main_frame, text="Yes", variable=var_exang, bg="#f0f0f0").grid(row=8, column=1, sticky="w")

ent_oldpeak = create_input("ST Depression:", 9)

tk.Label(main_frame, text="Slope (0-2):", bg="#f0f0f0").grid(row=10, column=0, sticky="w")
var_slope = tk.IntVar(value=0)
ttk.OptionMenu(main_frame, var_slope, 0, 1, 2).grid(row=10, column=1, sticky="ew")

tk.Label(main_frame, text="Major Vessels (0-3):", bg="#f0f0f0").grid(row=11, column=0, sticky="w")
var_ca = tk.IntVar(value=0)
ttk.OptionMenu(main_frame, var_ca, 0, 1, 2, 3).grid(row=11, column=1, sticky="ew")

tk.Label(main_frame, text="Thalassemia (0-2):", bg="#f0f0f0").grid(row=12, column=0, sticky="w")
var_thal = tk.IntVar(value=0)
ttk.OptionMenu(main_frame, var_thal, 0, 1, 2).grid(row=12, column=1, sticky="ew")

def clear_fields():
    ent_age.delete(0, tk.END)
    ent_trestbps.delete(0, tk.END)
    ent_chol.delete(0, tk.END)
    ent_thalach.delete(0, tk.END)
    ent_oldpeak.delete(0, tk.END)
    lbl_result.config(text="")
    lbl_meds.config(text="")

btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=20)

btn_predict = tk.Button(btn_frame, text="Predict Disease & Medicine", command=predict_medicine, 
                        bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), padx=10, pady=5)
btn_predict.grid(row=0, column=0, padx=10)

btn_clear = tk.Button(btn_frame, text="Clear", command=clear_fields, 
                      bg="#f44336", fg="white", font=("Arial", 12, "bold"), padx=10, pady=5)
btn_clear.grid(row=0, column=1, padx=10)

lbl_result = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#f0f0f0")
lbl_result.pack()

lbl_meds = tk.Label(root, text="", font=("Arial", 11, "italic"), bg="#f0f0f0", justify="center")
lbl_meds.pack(pady=10)

ent_age.insert(0, "45")
ent_trestbps.insert(0, "130")
ent_chol.insert(0, "240")
ent_thalach.insert(0, "150")
ent_oldpeak.insert(0, "1.5")

root.mainloop()