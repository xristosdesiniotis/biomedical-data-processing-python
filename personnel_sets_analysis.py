import pickle

# αρχικοποίηση των συνόλων

me = set() # σύνολο ανδρών εργαζομένων
fe = set() # σύνολο γυναικών εργαζομένων 
doc = set() # σύνολο γιατρών
nur = set() # σύνολο νοσηλευτών
sec = set() # σύνολο γραμματέων
u1 = set() # εργαζόμενοι στην μονάδα unit1
u2 = set() # εργαζόμενοι στην μονάδα unit2
u3 = set() # εργαζόμενοι στην μονάδα unit3

def read_file(filePath):
    """
    Ανοίγει και διαβάζει το αρχείο personnel.txt και επιστρέφει συμβολοσειρά 
    με το περιεχόμενο του.
    """
    with open(filePath, "r", encoding="utf-8") as f:
        data = f.read()
    return data
  
def load_sets():
    """
    Διαβάζει το περιεχόμενο του αρχείου personnel.txt
    και προσθέτει στα σύνολα τα δεδομένα: φύλο, κατηγορία
    εργαζομένου και μονάδες απασχόλησης.
    """
    text = read_file("personnel.txt")
    
    # Διαχωρισμός αρχείου σε γραμμές
    lines = text.strip().splitlines()
    for i in lines:
        # Διαχωρισμός γραμμής σύμφωνα με το κόμμα
        parts = i.split(",")
        name = parts[0].strip() # Ονοματεπώνυμο
        gender = parts[1].strip() # Φύλο (m/f)
        role = parts[2].strip() # Ρόλος (doc/sec/nur)
        
        # Λίστα με μονάδες στις οποιές εργάζονται
        units = []
        for x in parts[3:]:
            units.append(x.strip())

        # Προσθήκη φύλου
        if gender == "f":
            fe.add(name)
        elif gender == "m":
            me.add(name)
        
        # Προσθήκη κατηγορίας εργαζομένου
        if role == "doc":
            doc.add(name)
        elif role == "sec":
            sec.add(name)
        elif role == "nur":
            nur.add(name)
        
        # Προσθήκη μονάδων εργασίας
        for unit in units:
            if unit == "unit1":
                u1.add(name)
            elif unit == "unit2":
                u2.add(name)
            elif unit == "unit3":
                u3.add(name)

# εκτύπωση set
def show_set(hint, s):
    """
    Εκτυπώνει τα στοιχεία του συνόλου s που
    έχει επικεφαλίδα το hint
    """
    print(hint)
    
    if len(s) == 0:
        print("Δεν βρέθηκαν στοιχεία στο σύνολο")
    else:
        # Εκτύπωση ονομάτων με αλφαβητική σειρά
        for name in sorted(s):
            print("-",name)
    print("") # Κενή γραμμή για στυλιστική εμφάνιση

# οι άνδρες που δουλεύουν στην μονάδα unit1
def men_unit1():
    results_man = set()
 
    for name in me:
        if name in u1:
            results_man.add(name)
    
    show_set("Άνδρες που δουλεύουν στην μονάδα unit1", results_man)

# όλοι όσοι δουλεύουν στην μονάδα unit1 αλλά όχι στις μονάδες unit2 ή unit3
def unit1_not_unit2_not_unit3():
    results_unit1 = set()
   
    for name in u1:
        if name not in u2 and name not in u3:
            results_unit1.add(name)
    
    show_set("όλοι όσοι δουλεύουν στην μονάδα unit1 αλλά όχι στις μονάδες unit2 ή unit3", results_unit1)

# οι γυναίκες γιατροί
def f_doc():
    results_female = set()
    
    for name in fe:
        if name in doc:
            results_female.add(name)

    show_set("οι γυναίκες γιατροί",results_female)
    
# όλοι οι νοσηλευτές που δουλεύουν είτε στην μονάδα unit1 ή στη unit2
def doc_u1_u2():
    results_nur = set()
    
    for name in nur:
        if name in u1 or name in u2:
            results_nur.add(name)

    show_set("όλοι οι νοσηλευτές που δουλεύουν είτε στην μονάδα unit1 ή στη unit2", results_nur)

# οι άνδρες γιατροί που δεν δουλεύουν στην μονάδα unit2
def m_doc_not_u2():
    results_doc = set()
    
    for name in me:
        if name in doc and name not in u2:
            results_doc.add(name)
    
    show_set("οι άνδρες γιατροί που δεν δουλεύουν στην μονάδα unit2", results_doc)

# αποθήκευση όλων τον συνόλων ως ένα λεξικό σε δυαδικό αρχείο
 
def save_bin():
    """
    Αποθηκεύει τα σύνολα φύλου και ρόλων 
    σε δυαδικό αρχείο (pickle) ως λεξικό
    """
    data = {}
    data["men"] = me
    data["women"] = fe
    data["doctors"] = doc
    data["nurses"] = nur
    data["secretaries"] = sec

    with open("personnel.bin", "wb") as f:
        pickle.dump(data, f)

    print("Τα σύνολα αποθηκεύτηκαν στο αρχείο personnel.bin")

# άνοιγμα  δυαδικού αρχείου   
def load_bin():
    """
    Παίρνει τα σύνολα απο το δυαδικό αρχείο
    και τα εκτυπώνει με τη show_set().
    """
    with open("personnel.bin", "rb") as f:
        data = pickle.load(f)

    for key in data:
        title = "Σύνολο: " + key
        show_set(title, data[key])

#### κυρίως πρόγραμμα ####
# αρχικά σύνολα
# φόρτωση δεδομένων από το αρχείο
load_sets()

# εκτύπωση αρχικών συνόλων
show_set("Ανδρες (me):", me)
show_set("Γυναίκες (fe):", fe)
show_set("Γιατροί (doc):", doc)
show_set("Νοσηλευτές (nur):", nur)
show_set("Γραμματείς (sec):", sec)
show_set("Μονάδα unit1 (u1):", u1)
show_set("Μονάδα unit2 (u2):", u2)
show_set("Μονάδα unit3 (u3):", u3)

### κλήση συναρτήσεων
# ερωτήματα (Ι–V)
men_unit1()
unit1_not_unit2_not_unit3()
f_doc()
doc_u1_u2()
m_doc_not_u2()

# αποθήκευση και φόρτωση από δυαδικό αρχείο
save_bin()
load_bin()






