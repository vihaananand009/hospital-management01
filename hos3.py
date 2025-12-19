class Patient:
    def __init__(self, pid, name, age, disease):
        self.pid = pid
        self.name = name
        self.age = age
        self.disease = disease

class HospitalManagementSystem:
    def __init__(self):
        self.patients = {}

    def add_patient(self):
        pid = input("Enter Patient ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        disease = input("Enter Disease: ")

        patient = Patient(pid, name, age, disease)
        self.patients[pid] = patient
        print("Patient added successfully.n")

    def view_patient(self):
        pid = input("Enter Patient ID to view: ")
        if pid in self.patients:
            p = self.patients[pid]
            print(f"nPatient ID: {p.pid}")
            print(f"Name: {p.name}")
            print(f"Age: {p.age}")
            print(f"Disease: {p.disease}n")
        else:
            print("Patient not found.n")

    def delete_patient(self):
        pid = input("Enter Patient ID to delete: ")
        if pid in self.patients:
            del self.patients[pid]
            print("Patient deleted.n")
        else:
            print("Patient not found.n")

    def menu(self):
        while True:
            print("n--- Hospital Management System ---")
            print("1. Add Patient")
            print("2. View Patient")
            print("3. Delete Patient")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_patient()
            elif choice == "2":
                self.view_patient()
            elif choice == "3":
                self.delete_patient()
            elif choice == "4":
                print("Exiting...")
                break
            else:
                print("Invalid choice.n")


if __name__ == "__main__":
    system = HospitalManagementSystem()
    system.menu()  
		  