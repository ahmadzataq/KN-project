import tkinter as tk

def count():
    try:
        price = float(entry_price.get())
        discount = float(entry_discount.get())
        quantity = int(entry_quantity.get())

        total = price * quantity
        total_discount = total - (total * discount / 100)

        label_result.config(text="Total after discount: Rp " + str(round(total_discount)))
    except:
        label_result.config(text="Enter the correct amount!")

window = tk.Tk()
window.title("Discount Calculator")
window.geometry("300x200")

tk.Label(window, text="Price:").pack()
entry_price = tk.Entry(window)
entry_price.pack()

tk.Label(window, text="Discount (%):").pack()
entry_discount = tk.Entry(window)
entry_discount.pack()

tk.Label(window, text="Quantity:").pack()
entry_quantity = tk.Entry(window)
entry_quantity.pack()

tk.Button(window, text="Count", command=count).pack()

label_result = tk.Label(window, text="")
label_result.pack()

window.mainloop()