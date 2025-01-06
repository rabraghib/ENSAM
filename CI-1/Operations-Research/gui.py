import script
import numpy as np
import tkinter as tk
from tkinter import messagebox

class FilteringSystemGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Système de filtrage")
        self.root.minsize(1000, 600)

        self.resources = {}
        self.filtersCount = 0
        self.filters_efficiency = []
        self.latency_matrix = []

        inputs_frame = tk.Frame(root)
        inputs_frame.pack(side=tk.LEFT)

        self.__init_resources(inputs_frame)
        self.__init_filters(inputs_frame)

        results_frame = tk.Frame(root)
        results_frame.pack(side=tk.RIGHT, fill=tk.X, expand=True)

        self.__init_results(results_frame)
        
    def __init_resources(self, root):
        resource_frame = tk.Frame(root)
        resource_frame.pack(padx=10, pady=10)

        add_resource_frame = tk.Frame(resource_frame)
        add_resource_frame.pack(side=tk.LEFT, padx=10, pady=10)

        tk.Label(add_resource_frame, text="Nom de la Ressource :").grid(row=0, column=0, padx=5, pady=5)
        self.resource_name_entry = tk.Entry(add_resource_frame, width=20)
        self.resource_name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(add_resource_frame, text="Pourcentage d'Utilisation (%):").grid(row=1, column=0, padx=5, pady=5)
        self.usage_percentage_entry = tk.Entry(add_resource_frame, width=20)
        self.usage_percentage_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(add_resource_frame, text="Facteur d'Importance :").grid(row=2, column=0, padx=5, pady=5)
        self.importance_factor_entry = tk.Entry(add_resource_frame, width=20)
        self.importance_factor_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(add_resource_frame, text="Ajouter Ressource", command=self.add_resource).grid(row=3, column=0, columnspan=2, pady=10)

        self.resources_list = tk.Listbox(resource_frame, width=50, height=10)
        self.resources_list.pack(side=tk.RIGHT, padx=10, pady=10)

    def __init_filters(self, root):
        filter_frame = tk.Frame(root)
        filter_frame.pack(padx=10, pady=10)

        tk.Label(filter_frame, text="Nombre de Filtres (entre utilisateur et serveur):").grid(row=0, column=0, padx=5, pady=5)
        self.filter_count_entry = tk.Entry(filter_frame, width=20)
        self.filter_count_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Button(filter_frame, text="Configurer Filtres", command=self.configure_filters).grid(row=1, column=0, columnspan=2, pady=10)

        self.filters_frame = tk.Frame(root)
        self.filters_frame.pack(padx=10, pady=10)


    def calculate(self):
        b = np.average(
            [x[0] for x in self.resources.values()],
            weights=[x[1] for x in self.resources.values()]
        )
        a = 1 - b
        self.params_label.config(text=f"a= {a}\t;\tb={b}")
        
        result = script.dijkstra_modified(self.latency_matrix, self.filters_efficiency, a, b)
        last_result_item = result[self.filtersCount - 1]

        self.latency_label.config(text=f"Latence: {last_result_item[0]}ms")
        self.efficiency_label.config(text=f"Efficacité Finale: {(1-last_result_item[1])*100}%")
 
        formatted_path = " -> ".join([
            "User" if i==0 else 'Server' if i == self.filtersCount - 1 else f"F{i}"
                for i in last_result_item[2]
        ])

        self.path_label.config(text=formatted_path)

    def __init_results(self, root):
        tk.Label(root, text="[Min] z = a * latence + b * trafic malveillant").pack(pady=10)
        self.params_label = tk.Label(root, text="a=\t;\tb=")
        self.params_label.pack(pady=5, padx=10)

        tk.Label(root, text="Résultats:").pack(pady=10)
        self.latency_label = tk.Label(root, text="Latence: ")
        self.latency_label.pack(pady=5, padx=10, anchor="w")
        self.efficiency_label = tk.Label(root, text="Efficacité Finale: ")
        self.efficiency_label.pack(pady=5, padx=10, anchor="w")

        tk.Label(root, text="Chemin:").pack(pady=10)
        self.path_label = tk.Label(root, text="")
        self.path_label.pack(pady=5, padx=10)

        tk.Button(root, text="Calculer", command=self.calculate).pack(pady=10)

    def configure_filters(self):
        try:
            self.filtersCount = int(self.filter_count_entry.get())
            if self.filtersCount <= 0:
                raise ValueError("Le nombre de filtres doit être supérieur à 0.")
            self.filtersCount += 2

            # Clear any previous filter inputs
            for widget in self.filters_frame.winfo_children():
                widget.destroy()

            tk.Label(self.filters_frame, text="Efficacité des Filtres").grid(row=1, column=0, columnspan=2, pady=5)

            self.filters_efficiency = []
            for i in range(self.filtersCount):
                isDisabled = i == 0 or i == self.filtersCount - 1
                titleText = "User" if i == 0 else "Server" if i == self.filtersCount - 1 else f"Filtre {i} (%):"

                tk.Label(self.filters_frame, text=titleText).grid(row=i + 2, column=0, padx=5, pady=5)
                if isDisabled:
                    label = tk.Label(self.filters_frame, text="0", width=10)
                    label.grid(row=i + 2, column=1, padx=5, pady=5)
                    self.filters_efficiency.append(None)
                else:
                    efficiency_entry = tk.Entry(self.filters_frame, width=10)
                    efficiency_entry.grid(row=i + 2, column=1, padx=5, pady=5)
                    self.filters_efficiency.append(efficiency_entry)

            tk.Label(self.filters_frame, text="Graphique des Latences (ms)").grid(
                row=0, column=3, columnspan=self.filtersCount+1, pady=10, padx=10
            )

            self.latency_entries = []
            for i in range(self.filtersCount):
                row_entries = []
                for j in range(self.filtersCount):
                    if i == j or j == 0 or i == self.filtersCount - 1:
                        label = tk.Label(self.filters_frame, text="--", width=5, relief="ridge")
                        label.grid(row=i+2, column=j + 5, padx=2, pady=2)
                        row_entries.append(None)
                    else:
                        entry = tk.Entry(self.filters_frame, width=5, justify="center")
                        entry.grid(row=i+2, column=j + 5, padx=2, pady=2)
                        row_entries.append(entry)
                self.latency_entries.append(row_entries)

            for i in range(self.filtersCount):
                labelText = "U" if i == 0 else "S" if i == self.filtersCount - 1 else f"F{i}"
                tk.Label(self.filters_frame, text=labelText, width=5).grid(row=i+2, column=4, padx=5, pady=5)
                tk.Label(self.filters_frame, text=labelText, width=5).grid(row=1, column=i+5, padx=5, pady=5)

            tk.Button(self.filters_frame, text="Soumettre", command=self.submit_filters).grid(row=self.filtersCount + 2, column=0, columnspan=self.filtersCount+4, pady=10)

        except ValueError as e:
            messagebox.showerror("Erreur de Saisie", str(e))

    def submit_filters(self):
        try:
            # Validate and save efficiencies
            efficiencies = [
                float(entry.get()) if entry else 0 for entry in self.filters_efficiency
            ]
            for efficiency in efficiencies:
                if efficiency < 0 or efficiency > 100:
                    raise ValueError("L'efficacité des filtres doit être entre 0 et 100.")
            self.filters_efficiency = map(lambda x: x / 100, efficiencies)

            # Validate and save latencies
            self.latency_matrix = []
            for i in range(self.filtersCount):
                row_latencies = []
                for j in range(self.filtersCount):
                    if i == j or j == 0 or i == self.filtersCount - 1:
                        row_latencies.append(0)  # No latency for self-loops
                    else:
                        entry = self.latency_entries[i][j]
                        value = float(entry.get()) if entry.get() else 0
                        row_latencies.append(value)
                self.latency_matrix.append(row_latencies)

            messagebox.showinfo("Filtres Soumis", "Les données des filtres et des latences ont été enregistrées.")
        except ValueError as e:
            messagebox.showerror("Erreur de Saisie", f"Erreur dans les entrées : {e}")

    def add_resource(self):
        try:
            name = self.resource_name_entry.get().strip()
            if not name:
                raise ValueError("Le nom de la ressource ne peut pas être vide.")

            usage = float(self.usage_percentage_entry.get())
            if usage < 0 or usage > 100:
                raise ValueError("Le pourcentage d'utilisation doit être entre 0 et 100.")
            
            importance = float(self.importance_factor_entry.get())

            self.resources[name] = (usage/100, importance)
            
            self.resources_list.insert(tk.END, f"{name}: Utilisation={usage}%, Importance={importance}")
            # Clear the entries
            self.resource_name_entry.delete(0, tk.END)
            self.usage_percentage_entry.delete(0, tk.END)
            self.importance_factor_entry.delete(0, tk.END)

        except ValueError as e:
            messagebox.showerror("Erreur de Saisie", str(e))

    def submit_nodes(self):
        try:
            node_count = int(self.node_count_entry.get())
            if node_count <= 0:
                raise ValueError("Le nombre de noeuds doit être supérieur à 0.")

            messagebox.showinfo("Noeuds Soumis", f"Vous avez entré {node_count} noeuds.")
            self.node_count_entry.delete(0, tk.END)

        except ValueError as e:
            messagebox.showerror("Erreur de Saisie", str(e))