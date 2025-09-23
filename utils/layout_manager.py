class LayoutManager:
    def __init__(self, layout="grid"):
        self.layout = layout

    def apply(self, widget, parent=None, row=None, column=None, **kwargs):
        if self.layout == "grid":
            if parent:
                parent.columnconfigure(column or 0, weight=1)
                parent.rowconfigure(row or 0, weight=1)
            widget.grid(row=row, column=column, padx=10, pady=10, sticky=kwargs.get("sticky", "ew"))
        elif self.layout == "pack":
            widget.pack(padx=10, pady=10, anchor=kwargs.get("anchor", "center"))
        elif self.layout == "place":
            widget.place(relx=kwargs.get("relx", 0.5), rely=kwargs.get("rely", 0.5), anchor="center")
        else:
            raise ValueError(f"Unsupported layout: {self.layout}")

