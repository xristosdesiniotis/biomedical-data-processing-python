recod_time = {"m": "Morning", "a":"Afternoon", "e":"Evening"}
available_exams = {1: "Αρτηριακή πίεση",
                   2: "Παλμοί",
                   3: "Πυρετός",
                   4: "Κορεσμός οξυγόνου"}
patients = {"11111111111":{"f_name": "Nikos", "s_name":"Papadopoulos"},
                  "22222222222":{"f_name": "Petros", "s_name": "Xristakopoulos"}
            }

daily_exams = {"11111111111":{"2022-11-22":{"m":{1:14.5, 2:90, 3:36.6, 4:99},
                                                                           "a":{1:14.5, 2:92, 3:35.6, 4:98},
                                                                           "e":{1:19.5, 2:90, 3:36.6, 4:97}
                                                                           },
                                                  "2022-11-23":{"m":{1:16.5, 2:90, 3:38.6, 4:99},
                                                                          "a":{1:14.0, 2:92, 3:35.6, 4:99},
                                                                         "e":{1:18.2, 2:78, 3:39.6, 4:96}
                                                                        },
                                                   },
                        "22222222222":{"2022-11-22":{"m":{1:15.5, 2:60, 3:36.6, 4:97},
                                                                          "a":{1:18.5, 2:70, 3:35.6, 4:99},
                                                                         "e":{1:18.5, 2:90, 3:38.6, 4:98}
                                                                         }
                                                     }
                        }


def register_patient():
    """
    Εγγραφή νέου ασθενή (ή ενημέρωση υπάρχοντα).
    Ζητάει ΑΜΚΑ και αφού ελέγχει την εγκυρότητα του:
      Αν υπάρχει ήδη, ρωτάει για ενημέρωση προηγούμενων στοιχείων
      Αν δεν υπάρχει, ζητά ονοματεπώνυμο και το προσθέτει στο σύστημα.
    """
    amka = input("Δώσε ΑΜΚΑ (11 ψηφία) ")
    
    # Έλεγχος το ΑΜΚΑ να αποτελείται από 11 ψηφία και μόνο αριθμούς
    if len(amka) == 11 and amka.isdigit():
        
       # Ο ασθενής υπάρχει ήδη
       if amka in patients:
          answer =  input("Θέλετε ενημέρωση στοιχείων;(ναι,όχι) ")
          answer = answer.strip().lower()
          
          # Αν ο χρήστης απαντήσει "ναι" τότε ενημερώνουμε τα στοιχεία του ασθενή
          if answer == "ναι":
              new_first_name = input("Δώσε όνομα: ")
              new_first_name = new_first_name.strip()
              
              # Το όνομα δεν πρέπει να είναι κενό
              if not new_first_name:
                      print("Το όνομα δεν μπορεί να είναι κενό.")
                      return
              new_second_name = input("Δώσε επώνυμο: ")
              new_second_name = new_second_name.strip()
              
              # Το επώνυμο δεν πρέπει να είναι κενό
              if not new_second_name:
                      print("Το επώνυμο δεν μπορεί να είναι κενό.")
                      return
            
              # Ενημέρωση των στοιχείων του ασθενή στο λεξικό
              patients[amka]["f_name"] = new_first_name
              patients[amka]["s_name"] = new_second_name
              print("Τα στοιχεία του ασθενή ενημερώθηκαν")
          
          # Αν δεν επιθυμεί ενημέρωση
          else:
              print("Δεν πραγματοποιήθηκε ενημέρωση στοιχείων του ασθενή")
              return 
      
       # Νέος ασθενής που δεν υπάρχει στο λεξικό
       else: 
            new_first_name = input("Δώσε όνομα: ")
            new_first_name = new_first_name.strip()
            
            # Έλεγχος αν το όνομα είναι κενό
            if not new_first_name:
                  print("Το όνομα δεν μπορεί να είναι κενό.")
                  return
            new_second_name = input("Δώσε επώνυμο: ")
            new_second_name = new_second_name.strip()
            
            # Έλεγχος αν το επώνυμο είναι κενό
            if not new_second_name:
                 print("Το επώνυμο δεν μπορεί να είναι κενό.")
                 return
             
            # Εισαγωγή νέου ασθενή στο μητρώο
            patients[amka] = {
                "f_name" : new_first_name,
                "s_name" : new_second_name
            }
            
            # Επιτυχής καταχώρηση ασθενή σε μητρώο και εμφάνιση στοιχείων του
            print(f"Καταχωρήθηκε ο ασθενής με ΑΜΚΑ: {amka}, {new_first_name} {new_second_name}")
            
    # Μη έγκυρο ΑΜΚΑ
    else:
        print("Μη έγκυρο ΑΜΚΑ , προσπαθείστε ξανά")
        return
     
     
def add_daily_examinations():
    """
    Καταχώρηση ημερήσιων εξετάσεων του ασθενή.
    Ζητά ΑΜΚΑ και το ελέγχει ως προς την εγκυρότητα και την υπάρξη του.
    Ζητά τον τύπο της βάρδιας (m/a/e) και τις μετρήσεις.
    Αποθηκεύει τις μετρήσεις για κάθε ασθενή στο daily_exams.
    Το σύστημα δίνει αυτόματα ως ημερομηνία την σημερινή.
    """
    
    amka = input("Εισάγετε το ΑΜΚΑ: ")
    
    # Έλεγχος εγκυρότητας ΑΜΚΑ
    if len(amka) == 11 and amka.isdigit():
        
      # Έλεγχος αν ο ασθενής υπάρχει στο μητρώο 
      if amka in patients:
          
        # Δίνεται αυτόματα η σημερινή ημερομηνία
        from datetime import datetime
        today = datetime.now().strftime("%Y-%m-%d")
        shift = input("Δώσε βάρδια εξέτασης(m/a/e): ")
        shift = shift.strip().lower()
        
        # Έλεγχος εγκυρότητας του τύπου της βάρδιας
        if shift == 'm' or shift == 'a' or shift =='e':
         
           # Ζητά αρτηριακή πίεση με έλεγχο εγκυρότητας
           try:
              pressure = float(input("Δώσε αρτηριακή πίεση(float): "))
           except ValueError: 
              print("Λάθος τιμή")
              return
          
           # Ζητά παλμούς με έλεγχο εγκυρότητας
           try:
              beat = int(input("Δώσε παλμούς(integer): "))
           except ValueError: 
              print("Λάθος τιμή")
              return
          
           # Ζητά θερμοκρασία με έλεγχο εγκυρότητας
           try:
              temperature = float(input("Δώσε πυρετό(float): "))
           except ValueError: 
               print("Λάθος τιμή")
               return
           
           # Ζητά κορεσμό οξυγόνου με έλεγχο εγκυρότητας
           try:
              oxygen = int(input("Δώσε κορεσμό οξυγόνου(integer): "))
           except ValueError: 
              print("Λάθος τιμή")
              return
          
           # Αν δεν υπάρχει το ΑΜΚΑ στο σύστημα, δημουργείτε κενή εγγραφή
           if amka not in daily_exams:
               daily_exams[amka] = {}
               
           # Αν δεν υπάρχει η σημερινή ημερομηνία στο σύστημα, την καταχωρούμε
           if today not in daily_exams[amka]:
               daily_exams[amka][today] = {}
               
           # Καταχωρούμε τις εξετάσεις για την συγκεκριμένη βάρδια
           daily_exams[amka][today][shift] = {1: pressure, 2: beat, 3: temperature, 4: oxygen}
           print("Οι εξετάσεις καταχωρήθηκαν στο σύστημα")
           
        # Μη έγκυρη βάρδια
        else:
           print("Λάθος εισαγωγή βάρδιας εισόδου")
           return 
       
      # Το ΑΜΚΑ δεν υπάρχει στο μητρώο 
      else:
        print("Το ΑΜΚΑ του ασθενή δεν βρέθηκε")
        return
    
    # Μη έγκυρο ΑΜΚΑ
    else:
        print("Μη έγκυρο ΑΜΚΑ, ξανά προσπαθείστε")
        return

def patients_list():
    """
    Εκτύπωση λίστας ασθενών.
    Εκτυπώνει τους ασθενείς ταξινομημένους με βάση το ΑΜΚΑ.
    Αν δεν υπάρχουν ασθενείς στην λίστα , εκτυπώνει σχετικό μήνυμα.
    """
    print("---------------------Λίστα ασθενών-------------------")
    
    # Έλεγχος αν το μητρώο δεν περιέχει κανέναν ασθενή
    if not patients:
        print("Δεν βρέθηκαν καταχωρημένοι ασθενείς")
        return
    
    # Εμφάνιση όλων των ασθενών ταξινομημέμων βάση των ΑΜΚΑ
    for i, amka in enumerate(sorted(patients.keys())):
        fname = patients[amka]["f_name"]
        sname = patients[amka]["s_name"]
        print(f"{i} ) AMKA: {amka} ,  Ονομα: {fname} ,  Επώνυμο: {sname}")
    print("------------------------------------------------------")

def patient_history():
    """
    Εμφάνιση ιστορικού εξετάσεων ασθενών.
    Ζητά ΑΜΚΑ με έλεγχο εγκυρότητας.
    Εμφανίζει όλες τις ημερομηνίες/βάρδιες/μετρήσεις του ασθενή εφόσον υπάρχουν.
    Ρωτάει αν θέλει ο χρήστης να συνεχίσει με άλλον ασθενή
    """
    exam_names = {
        1: "Πίεση",
        2: "Παλμοί",
        3: "Πυρετός",
        4: "Οξυγόνο"
    }
    
    # Επανάληψη ώστε ο χρήστης να ψάξει όσους ασθενείς θέλει
    while True:
        amka = input("Δώσε ΑΜΚΑ ")
        
        # Έλεγχος εγκυρότητας ΑΜΚΑ
        if len(amka) == 11 and amka.isdigit():
            
            # Έλεγχος ύπαρξης στο μητρώο
            if amka in patients:
                
                # Ελέγχει αν υπάρχουν εξετάσεις για το συγκεκριμένο ΑΜΚΑ
                if amka in daily_exams:
                    
                    # Εμφάνιση εξετάσεων ταξινομημένες με βάση την ημερομηνία
                    for date in sorted(daily_exams[amka].keys()):
                        print(f"Ημερομηνία:{date}")
                        
                        # Για κάθε βάρδια της συγκεκριμένης ημερομηνίας
                        for shift in daily_exams[amka][date]:
                            
                            # Εμφάνιση βάρδιας
                            print(f"Βάρδια: {shift}")
                            exams = daily_exams[amka][date][shift]
                            
                            # Εκτύπωση των 4 εξετάσεων
                            for exam_id in (1,2,3,4):
                                value = exams.get(exam_id)
                                if value is not None:
                                    print(f" {exam_names[exam_id]}: {value}")
                                    
                # Δεν βρέθηκαν εξετάσεις για τον ασθενή
                else:
                    print("Δεν βρέθηκαν εξετάσεις για τον ασθενή")
                
            # Το ΑΜΚΑ δεν αντιστοιχεί σε καταχωρημένο ασθενή στο μητρώο
            else:
                print("Το ΑΜΚΑ δεν αντιστοιχεί σε καταχωρημένο ασθενή")
                
        # Μη έγκυρο ΑΜΚΑ, συνεχίζεται ο βρόγχος
        else:
            print("Λάθος εισαγωγή ΑΜΚΑ")
            continue
        
        # Ερώτηση αν θέλει να ψάξει άλλον ασθενή
        x = input("Θέλετε να δείτε το ιστορικό άλλου ασθενή:(Δώσε Ν (Ναι) ή Ο(Οχι)) ")
        x = x.strip().lower()
        
        # Αν η απάντηση είναι "ο" σταματάμε
        if x == 'ο':
           break
    return

        
def delete_patient():
    """
    Διαγράφει ασθενή.
    Ζητά ΑΜΚΑ με έλεγχο εγκυρότητας.
    Αν υπάρχει, διαγράφει τον ασθενή από το μητρώο.
    Διαγράφει και τις εξετάσεις του ασθενή από το daily_exams , αν υπάρχουν.
    """
    amka = input("Δώσε το ΑΜΚΑ").strip()
    
    # Έλεγχος εγκυρότητας ΑΜΚΑ
    if len(amka) == 11 and amka.isdigit():
        
        # Έλεγχος αν υπάρχει ο ασθενής στο μητρώο
        if amka in patients:
            # Διαγραφή από το μητρώο 
            del patients[amka]
            print("Επιτυχής διαγραφή της καρτέλας του ασθενή")
            
            # Αν υπάρχουν εξετάσεις για τον ασθενή, τις διαγράφουμε και αυτές
            if amka in daily_exams:
                del daily_exams[amka]
                print("Επιτυχής διαγραφή εξετάσεων ασθενή")
        
        # Το ΑΜΚΑ δεν βρέθηκε
        else:
            print("Το ΑΜΚΑ δεν βρέθηκε")
            
    # Μη έγκυρο ΑΜΚΑ
    else: 
        print("Μη έγκυρο ΑΜΚΑ")
    return



def menu():
    while True:
        print("\n--- Σύστημα Διαχείρισης Ασθενών ---")
        print("1. Εγγραφή νέου ασθενή")
        print("2. Καταχώριση ημερήσιων εξετάσεων")
        print("3. Λίστα ασθενών")
        print("4. Ιστορικό ασθενή")
        print("5. Διαγραφή ασθενή")
        print("0. Έξοδος")

        choice = input("Επιλογή: ")

        if choice == "1":
            register_patient()
        elif choice == "2":
            add_daily_examinations()
        elif choice == "3":
            patients_list()
        elif choice == "4":
            patient_history()
        elif choice == "5":
            delete_patient()
        elif choice == "0":
            print("Έξοδος από το σύστημα")
            break
        else:
            print("Μη έγκυρη επιλογή")


menu()