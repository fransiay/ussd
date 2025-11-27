import tkinter as tk
from tkinter import messagebox, scrolledtext
import os

class USSDApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Service USSD - Mobile Money")
        self.root.geometry("500x650")
        self.root.configure(bg="#1a1a2e")
        
        self.fichier_utilisateur = "utilisateur.txt"
        self.utilisateur = []
        self.solde_epargne = 0
        
        # Zone d'affichage principale
        self.frame_principal = tk.Frame(root, bg="#1a1a2e")
        self.frame_principal.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Zone de texte pour afficher les messages
        self.text_output = scrolledtext.ScrolledText(
            self.frame_principal, 
            height=20, 
            width=50,
            font=("Courier New", 10),
            bg="#0f3460",
            fg="#e94560",
            insertbackground="white",
            state="disabled",
            wrap="word"
        )
        self.text_output.pack(pady=10)
        
        # Frame pour les entrées
        self.frame_input = tk.Frame(self.frame_principal, bg="#1a1a2e")
        self.frame_input.pack(fill="x", pady=10)
        
        tk.Label(self.frame_input, text="Entrée:", bg="#1a1a2e", fg="white", 
                font=("Arial", 10)).pack(side="left", padx=5)
        
        self.entry_input = tk.Entry(self.frame_input, font=("Arial", 12), width=30)
        self.entry_input.pack(side="left", padx=5)
        
        self.btn_submit = tk.Button(
            self.frame_input, 
            text="Envoyer", 
            command=self.traiter_entree,
            bg="#e94560",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2",
            padx=15
        )
        self.btn_submit.pack(side="left", padx=5)
        
        self.entry_input.bind("<Return>", lambda e: self.traiter_entree())
        
        # Variables d'état
        self.etape = "verification_fichier"
        self.tentatives = 3
        self.choix_principal = ""
        self.sous_choix = ""
        self.temp_data = {}
        
        self.demarrer()
    
    def afficher(self, message):
        """Affiche un message dans la zone de texte"""
        self.text_output.config(state="normal")
        self.text_output.insert("end", message + "\n")
        self.text_output.see("end")
        self.text_output.config(state="disabled")
    
    def effacer(self):
        """Efface la zone de texte"""
        self.text_output.config(state="normal")
        self.text_output.delete(1.0, "end")
        self.text_output.config(state="disabled")
    
    def demarrer(self):
        """Démarre l'application"""
        self.effacer()
        if os.path.exists(self.fichier_utilisateur):
            with open(self.fichier_utilisateur, "r") as f:
                lignes = f.read().splitlines()
                self.utilisateur = lignes
            self.afficher("Bienvenue, vos donnees ont ete chargees.")
            self.etape = "code_acces"
            self.demander_code_acces()
        else:
            self.afficher("Premiere utilisation : veuillez enregistrer vos informations.\n")
            self.etape = "nom"
            self.afficher("Nom :")
    
    def traiter_entree(self):
        """Traite l'entrée utilisateur selon l'étape"""
        entree = self.entry_input.get().strip()
        self.entry_input.delete(0, "end")
        
        if not entree:
            return
        
        # Afficher l'entrée de l'utilisateur
        self.afficher(f"> {entree}\n")
        
        if self.etape == "nom":
            self.traiter_nom(entree)
        elif self.etape == "prenom":
            self.traiter_prenom(entree)
        elif self.etape == "numero":
            self.traiter_numero(entree)
        elif self.etape == "pin":
            self.traiter_pin_inscription(entree)
        elif self.etape == "code_acces":
            self.traiter_code_acces(entree)
        elif self.etape == "menu_principal":
            self.traiter_menu_principal(entree)
        elif self.etape == "sous_menu_1":
            self.traiter_sous_menu_1(entree)
        elif self.etape == "envoi_nom":
            self.temp_data['nom'] = entree
            self.afficher("Entrez le numero :")
            self.etape = "envoi_num"
        elif self.etape == "envoi_num":
            self.temp_data['num'] = entree
            self.afficher("Entrez le montant a envoyer :")
            self.etape = "envoi_montant"
        elif self.etape == "envoi_montant":
            self.temp_data['montant'] = entree
            self.afficher(f"Souhaitez-vous envoyer {entree} XAF à {self.temp_data['nom']} ({self.temp_data['num']}) ? Entrez votre code PIN :")
            self.etape = "envoi_pin"
        elif self.etape == "envoi_pin":
            self.afficher(f"Envoi de {self.temp_data['montant']} XAF à {self.temp_data['nom']} effectue avec succes.\n")
            self.afficher_menu_principal()
        elif self.etape == "annuler_transaction":
            self.temp_data['transaction'] = entree
            self.afficher("Entrer la raison de l'annulation :")
            self.etape = "annuler_raison"
        elif self.etape == "annuler_raison":
            self.afficher("Entrez votre code PIN :")
            self.etape = "annuler_pin"
        elif self.etape == "annuler_pin":
            self.afficher("Transaction annuler.\n")
            self.afficher_menu_principal()
        elif self.etape == "sous_menu_2":
            self.traiter_sous_menu_2(entree)
        elif self.etape == "paiement_electricite_pin":
            self.afficher("entrez votre structure :")
            self.etape = "paiement_electricite_structure"
        elif self.etape == "paiement_electricite_structure":
            self.afficher("entrez le montant de la facture :")
            self.etape = "paiement_electricite_montant"
        elif self.etape == "paiement_electricite_montant":
            self.afficher("entrez le numero de facture :")
            self.etape = "paiement_electricite_num"
        elif self.etape == "paiement_electricite_num":
            self.afficher("valider votre paiement avec votre code pin :")
            self.etape = "paiement_electricite_validation"
        elif self.etape == "paiement_electricite_validation":
            self.afficher("facture payer\n")
            self.afficher_menu_principal()
        elif self.etape == "paiement_scolaire_matricule":
            self.afficher("entrer votre ville ou region :")
            self.etape = "paiement_scolaire_region"
        elif self.etape == "paiement_scolaire_region":
            self.afficher("entrez le montant :")
            self.etape = "paiement_scolaire_montant"
        elif self.etape == "paiement_scolaire_montant":
            self.afficher("saisiser le mois a payer :")
            self.etape = "paiement_scolaire_mois"
        elif self.etape == "paiement_scolaire_mois":
            self.afficher("Paiement des frais scolaires effectue avec succes.\n")
            self.afficher_menu_principal()
        elif self.etape == "paiement_tv_appli":
            self.afficher("entrer votre identifiant ou le numero de reabonnement :")
            self.etape = "paiement_tv_id"
        elif self.etape == "paiement_tv_id":
            self.afficher("entrer la formule choisie :")
            self.etape = "paiement_tv_formule"
        elif self.etape == "paiement_tv_formule":
            self.afficher("entrer le montant :")
            self.etape = "paiement_tv_montant"
        elif self.etape == "paiement_tv_montant":
            self.afficher("confirmer votre paiement :")
            self.etape = "paiement_tv_pin"
        elif self.etape == "paiement_tv_pin":
            self.afficher("Abonnement TV paye.\n")
            self.afficher_menu_principal()
        elif self.etape == "sous_menu_3":
            self.traiter_sous_menu_3(entree)
        elif self.etape == "forfait_validation":
            self.afficher("Forfait active.\n")
            self.afficher_menu_principal()
        elif self.etape == "sous_menu_4":
            self.traiter_sous_menu_4(entree)
        elif self.etape == "epargne_deposer":
            self.afficher("Code PIN :")
            self.etape = "epargne_deposer_pin"
        elif self.etape == "epargne_deposer_pin":
            self.afficher(f"{self.temp_data.get('montant', '0')} XAF deposes.\n")
            self.afficher_menu_epargne()
        elif self.etape == "epargne_retirer":
            self.temp_data['montant_retrait'] = entree
            self.afficher("Code PIN :")
            self.etape = "epargne_retirer_pin"
        elif self.etape == "epargne_retirer_pin":
            if entree == self.utilisateur[3]:
                montant = int(self.temp_data.get('montant_retrait', 0))
                if montant <= self.solde_epargne:
                    self.solde_epargne -= montant
                    self.afficher(f"{montant} XAF retires.\n")
                else:
                    self.afficher("Solde insuffisant.\n")
            else:
                self.afficher("Code PIN incorrect.\n")
            self.afficher_menu_epargne()
    
    def traiter_nom(self, nom):
        if nom.isalpha():
            self.utilisateur.append(nom)
            self.afficher("Prenom :")
            self.etape = "prenom"
        else:
            self.afficher("Erreur : le nom doit contenir uniquement des lettres.")
            self.afficher("Nom :")
    
    def traiter_prenom(self, prenom):
        if prenom.isalpha():
            self.utilisateur.append(prenom)
            self.afficher("Numero de telephone :")
            self.etape = "numero"
        else:
            self.afficher("Erreur : le prenom doit contenir uniquement des lettres.")
            self.afficher("Prenom :")
    
    def traiter_numero(self, numero):
        if numero.isdigit():
            self.utilisateur.append(numero)
            self.afficher("Code PIN secret (4 chiffres) :")
            self.etape = "pin"
        else:
            self.afficher("Erreur : le numero doit contenir uniquement des chiffres.")
            self.afficher("Numero de telephone :")
    
    def traiter_pin_inscription(self, pin):
        if pin.isdigit() and len(pin) == 4:
            self.utilisateur.append(pin)
            self.afficher("\nInformations enregistrees :")
            self.afficher(str(self.utilisateur))
            
            with open(self.fichier_utilisateur, "w") as f:
                for info in self.utilisateur:
                    f.write(str(info) + "\n")
            self.afficher("Informations enregistrees avec succes.\n")
            
            self.etape = "code_acces"
            self.demander_code_acces()
        else:
            self.afficher("Erreur : le PIN doit etre un nombre de 4 chiffres.")
            self.afficher("Code PIN secret (4 chiffres) :")
    
    def demander_code_acces(self):
        self.afficher("Entrez le code d'acces :")
    
    def traiter_code_acces(self, code):
        if code == "*122#":
            self.afficher("menu\n")
            self.afficher_menu_principal()
        else:
            self.tentatives -= 1
            if self.tentatives > 0:
                self.afficher(f"Code incorrect. Tentatives restantes : {self.tentatives}")
                self.afficher("Entrez le code d'acces :")
            else:
                self.afficher("Acces bloque. Trop de tentatives echouees.")
                self.btn_submit.config(state="disabled")
    
    def afficher_menu_principal(self):
        self.etape = "menu_principal"
        self.afficher("1. Envoie d'argent")
        self.afficher("2. paiement facture")
        self.afficher("3. Achat de credit et forfaits")
        self.afficher("4. epargne et prets")
        self.afficher("0. retour\n")
        self.afficher("Entrez votre choix :")
    
    def traiter_menu_principal(self, choix):
        self.choix_principal = choix
        
        if choix == "1":
            self.afficher("1. Abonne")
            self.afficher("2. Non abonne")
            self.afficher("3. Favoris")
            self.afficher("4. Annuler l'envoi")
            self.afficher("0. Retour\n")
            self.afficher("Choisissez une option :")
            self.etape = "sous_menu_1"
        
        elif choix == "2":
            self.afficher("1. Electricite")
            self.afficher("2. Frais scolaire")
            self.afficher("3. service TV")
            self.afficher("4. transports")
            self.afficher("0. Retour\n")
            self.afficher("Entrer votre choix :")
            self.etape = "sous_menu_2"
        
        elif choix == "3":
            self.afficher("1. Credit")
            self.afficher("2. Forfait Internet")
            self.afficher("3. Forfait Voix")
            self.afficher("4. Forfait SMS")
            self.afficher("5. Pack bonus")
            self.afficher("0. Retour\n")
            self.afficher("Entrer votre choix :")
            self.etape = "sous_menu_3"
        
        elif choix == "4":
            self.afficher_menu_epargne()
        
        elif choix == "0":
            self.afficher("Retour au menu principal\n")
            self.afficher_menu_principal()
        
        else:
            self.afficher("Choix invalide.\n")
            self.afficher_menu_principal()
    
    def traiter_sous_menu_1(self, sous_choix):
        if sous_choix == "1" or sous_choix == "2":
            self.afficher("Entrez le nom de l'abonne :" if sous_choix == "1" else "Entrez le nom du destinataire :")
            self.etape = "envoi_nom"
        
        elif sous_choix == "3":
            self.afficher("Nom du favori :")
            self.etape = "favori_nom"
        
        elif sous_choix == "4":
            self.afficher("Entrer la transaction a annuler :")
            self.etape = "annuler_transaction"
        
        elif sous_choix == "0":
            self.afficher_menu_principal()
        
        else:
            self.afficher("Choix invalide.\n")
            self.afficher_menu_principal()
    
    def traiter_sous_menu_2(self, sous_choix):
        if sous_choix == "1":
            self.afficher("Entrez votre code Pin :")
            self.etape = "paiement_electricite_pin"
        
        elif sous_choix == "2":
            self.afficher("Entrez votre numero matricule :")
            self.etape = "paiement_scolaire_matricule"
        
        elif sous_choix == "3":
            self.afficher("entrer le nom de votre service de streaming video :")
            self.etape = "paiement_tv_appli"
        
        elif sous_choix == "0":
            self.afficher_menu_principal()
        
        else:
            self.afficher("Choix invalide.\n")
            self.afficher_menu_principal()
    
    def traiter_sous_menu_3(self, sous_choix):
        if sous_choix == "2":
            self.afficher("1. 500 Mo - 1 jour")
            self.afficher("2. 1 Go - 3 jours")
            self.afficher("3. 2 Go - 7 jours")
            self.afficher("0. Retour\n")
            self.afficher("Choisissez un forfait Internet :")
            self.etape = "forfait_validation"
        
        elif sous_choix == "3":
            self.afficher("1. 10 min - 1 jour")
            self.afficher("2. 30 min - 3 jours")
            self.afficher("3. 1h - 7 jours")
            self.afficher("0. Retour\n")
            self.afficher("Choisissez un forfait Voix :")
            self.etape = "forfait_validation"
        
        elif sous_choix == "4":
            self.afficher("1. 50 SMS - 1 jour")
            self.afficher("2. 100 SMS - 2 jours")
            self.afficher("3. 300 SMS - 3 jours")
            self.afficher("4. 500 SMS - 7 jours")
            self.afficher("0. Retour\n")
            self.afficher("Choisissez un forfait SMS :")
            self.etape = "forfait_validation"
        
        elif sous_choix == "5":
            self.afficher("1. Pack Internet + Voix")
            self.afficher("2. Promo Nuit")
            self.afficher("3. Forfait Etudiant")
            self.afficher("0. Retour\n")
            self.afficher("Choisissez un bon plan :")
            self.etape = "forfait_validation"
        
        elif sous_choix == "0":
            self.afficher_menu_principal()
        
        else:
            self.afficher("Choix invalide.\n")
            self.afficher_menu_principal()
    
    def afficher_menu_epargne(self):
        self.etape = "sous_menu_4"
        self.afficher("1) Deposer")
        self.afficher("2) Retirer")
        self.afficher("3) Consulter solde")
        self.afficher("0) Retour\n")
        self.afficher("Entrez votre choix :")
    
    def traiter_sous_menu_4(self, sous_choix):
        if sous_choix == "1":
            self.afficher("Montant a deposer :")
            self.etape = "epargne_deposer"
            self.temp_data['montant'] = 0
        
        elif sous_choix == "2":
            self.afficher("Montant a retirer :")
            self.etape = "epargne_retirer"
        
        elif sous_choix == "3":
            self.afficher(f"Solde epargne : {self.solde_epargne} XAF\n")
            self.afficher_menu_epargne()
        
        elif sous_choix == "0":
            self.afficher_menu_principal()
        
        else:
            self.afficher("Choix invalide.\n")
            self.afficher_menu_epargne()


if __name__ == "__main__":
    root = tk.Tk()
    app = USSDApp(root)
    root.mainloop()