import tkinter as tk


wnd = tk.Tk()


wnd.title("pc-stonks by Soti")



stonks_lbl = tk.Label(wnd, text="pc-stonks")


stonks_lbl.pack(side="top")



price_lbl = tk.Label(wnd, text="price")


price_lbl.pack(side="top")


price_ent = tk.Entry(wnd)


price_ent.pack(side="top")



cost_lbl = tk.Label(wnd, text="cost")


cost_lbl.pack(side="top")


cost_ent = tk.Entry(wnd)


cost_ent.pack(side="top")



vat_lbl = tk.Label(wnd, text="vat % (depends on country)")


vat_lbl.pack(side="top")


vat_ent = tk.Entry(wnd)


vat_ent.insert(0, "0")


vat_ent.pack(side="top")

#sorry

def calc():

	try:
		price = float(price_ent.get())
		cost = float(cost_ent.get())
		rate = float(vat_ent.get())
	except ValueError:
		res_lbl.config(text="numbers only pls")
		return


	vat = price * rate / (100 + rate)
	profit = price - vat - cost
	res_lbl.config(text="vat: " + str(round(vat, 2)) + "\nprofit: " + str(round(profit, 2)))



calc_btn = tk.Button(wnd, text="calculate", command=calc)


calc_btn.pack(side="top")


res_lbl = tk.Label(wnd, text="")


res_lbl.pack(side="top")



wnd.mainloop()
