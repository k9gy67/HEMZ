import tkinter as tk
import time
import threading

def create_single_window(window_id):
    """Создаёт одно окно с уникальным заголовком"""
    window = tk.Toplevel()  
    window.title(f"Окно #{window_id}")
    window.geometry("1000x1000")
    window.resizable(False, False)
    window.attributes("-topmost", True)

    window.protocol("WM_DELETE_WINDOW", lambda: None)
    
    label = tk.Label(
        window, 
        text=f"hacked by k9gy",
        font=("Arial", 10)
    )
    label.pack(pady=20)
    

def open_windows_sequentially(interval=0.1, total_windows=50):
    """
    Открывает окна последовательно с заданным интервалом
    """
    root = tk.Tk()
    root.withdraw()  
    
    for i in range(1, total_windows + 1):
        create_single_window(i)
        time.sleep(interval)  
    
    
    root.mainloop()

if __name__ == "__main__":
    open_windows_sequentially(interval=0.1, total_windows=50)


import tkinter as tk
import time
import threading

def create_single_window(window_id):
    """Создаёт одно окно с уникальным заголовком"""
    window = tk.Toplevel()  
    window.title(f"Окно #{window_id}")
    window.geometry("500x500")
    window.resizable(False, False)
    window.attributes("-topmost", True)

    window.protocol("WM_DELETE_WINDOW", lambda: None)
    
    label = tk.Label(
        window, 
        text=f"hacked by k9gy",
        font=("Arial", 10)
    )
    label.pack(pady=20)
    

def open_windows_sequentially(interval=0.1, total_windows=50):
    """
    Открывает окна последовательно с заданным интервалом
    """
    root = tk.Tk()
    root.withdraw()  
    
    for i in range(1, total_windows + 1):
        create_single_window(i)
        time.sleep(interval)  
    
    
    root.mainloop()

if __name__ == "__main__":
    open_windows_sequentially(interval=0.1, total_windows=50)