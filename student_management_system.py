import csv
import os
from datetime import datetime

class StudentManagementSystem:
    def __init__(self, filename="students.csv"):
        self.filename = filename
        self.headers = ["Roll Number", "Name", "Marks", "Grade", "Date Added"]
        self.initialize_file()
    
    def initialize_file(self):
        """Create CSV file with headers if it doesn't exist"""
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(self.headers)
            print(f"✓ New file '{self.filename}' created successfully!")
    
    def calculate_grade(self, marks):
        """Calculate grade based on marks"""
        try:
            marks = float(marks)
            if marks >= 90:
                return "A+"
            elif marks >= 80:
                return "A"
            elif marks >= 70:
                return "B"
            elif marks >= 60:
                return "C"
            elif marks >= 50:
                return "D"
            else:
                return "F"
        except ValueError:
            return "Invalid"
    
    def add_student(self):
        """Add a new student record"""
        print("\n" + "="*50)
        print("ADD NEW STUDENT")
        print("="*50)
        
        # Get roll number
        while True:
            roll_no = input("Enter Roll Number: ").strip()
            if not roll_no:
                print("❌ Roll number cannot be empty!")
                continue
            if self.search_by_roll_number(roll_no, display=False):
                print("❌ Roll number already exists! Please use a unique roll number.")
                continue
            break
        
        # Get name
        name = input("Enter Student Name: ").strip()
        if not name:
            print("❌ Name cannot be empty!")
            return
        
        # Get marks
        while True:
            try:
                marks = float(input("Enter Marks (0-100): "))
                if 0 <= marks <= 100:
                    break
                else:
                    print("❌ Marks should be between 0 and 100!")
            except ValueError:
                print("❌ Please enter a valid number!")
        
        grade = self.calculate_grade(marks)
        date_added = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Add to file
        with open(self.filename, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([roll_no, name, marks, grade, date_added])
        
        print(f"\n✅ Student '{name}' added successfully!")
        self.display_student(roll_no)
    
    def search_by_roll_number(self, roll_no, display=True):
        """Search student by roll number"""
        with open(self.filename, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            
            for row in reader:
                if row and row[0] == roll_no:
                    if display:
                        self.display_student(roll_no)
                    return row
        if display:
            print(f"\n❌ No student found with Roll Number: {roll_no}")
        return None
    
    def search_student(self):
        """Search student by roll number or name"""
        print("\n" + "="*50)
        print("SEARCH STUDENT")
        print("="*50)
        print("1. Search by Roll Number")
        print("2. Search by Name")
        
        choice = input("\nEnter your choice (1-2): ").strip()
        
        if choice == '1':
            roll_no = input("Enter Roll Number to search: ").strip()
            self.search_by_roll_number(roll_no)
        
        elif choice == '2':
            name = input("Enter Name to search: ").strip().lower()
            found = False
            with open(self.filename, 'r') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                
                for row in reader:
                    if row and row[1].lower() == name:
                        self.display_student(row[0])
                        found = True
            
            if not found:
                print(f"\n❌ No student found with Name: {name}")
        
        else:
            print("❌ Invalid choice!")
    
    def update_student(self):
        """Update existing student record"""
        print("\n" + "="*50)
        print("UPDATE STUDENT")
        print("="*50)
        
        roll_no = input("Enter Roll Number of student to update: ").strip()
        student = self.search_by_roll_number(roll_no)
        
        if not student:
            return
        
        print("\nWhat would you like to update?")
        print("1. Name")
        print("2. Marks")
        print("3. Both Name and Marks")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        # Read all records
        records = []
        with open(self.filename, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)
            records = list(reader)
        
        # Update the record
        updated = False
        for i, row in enumerate(records):
            if row and row[0] == roll_no:
                if choice == '1':
                    new_name = input("Enter new name: ").strip()
                    if new_name:
                        records[i][1] = new_name
                        print(f"✅ Name updated to '{new_name}'")
                        updated = True
                
                elif choice == '2':
                    while True:
                        try:
                            new_marks = float(input("Enter new marks (0-100): "))
                            if 0 <= new_marks <= 100:
                                records[i][2] = new_marks
                                records[i][3] = self.calculate_grade(new_marks)
                                print(f"✅ Marks updated to {new_marks}")
                                print(f"✅ Grade updated to {records[i][3]}")
                                updated = True
                                break
                            else:
                                print("❌ Marks should be between 0 and 100!")
                        except ValueError:
                            print("❌ Please enter a valid number!")
                
                elif choice == '3':
                    new_name = input("Enter new name: ").strip()
                    if new_name:
                        records[i][1] = new_name
                    
                    while True:
                        try:
                            new_marks = float(input("Enter new marks (0-100): "))
                            if 0 <= new_marks <= 100:
                                records[i][2] = new_marks
                                records[i][3] = self.calculate_grade(new_marks)
                                print(f"✅ Name updated to '{new_name if new_name else student[1]}'")
                                print(f"✅ Marks updated to {new_marks}")
                                print(f"✅ Grade updated to {records[i][3]}")
                                updated = True
                                break
                            else:
                                print("❌ Marks should be between 0 and 100!")
                        except ValueError:
                            print("❌ Please enter a valid number!")
                
                else:
                    print("❌ Invalid choice!")
                break
        
        # Write back to file
        if updated:
            with open(self.filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(records)
            print("\n✅ Student record updated successfully!")
            self.display_student(roll_no)
    
    def delete_student(self):
        """Delete a student record"""
        print("\n" + "="*50)
        print("DELETE STUDENT")
        print("="*50)
        
        roll_no = input("Enter Roll Number of student to delete: ").strip()
        student = self.search_by_roll_number(roll_no)
        
        if not student:
            return
        
        # Confirm deletion
        confirm = input(f"\n⚠️  Are you sure you want to delete '{student[1]}'? (yes/no): ").strip().lower()
        
        if confirm == 'yes':
            # Read all records
            records = []
            with open(self.filename, 'r') as file:
                reader = csv.reader(file)
                header = next(reader)
                records = list(reader)
            
            # Remove the record
            new_records = [row for row in records if row and row[0] != roll_no]
            
            # Write back to file
            with open(self.filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(new_records)
            
            print(f"\n✅ Student '{student[1]}' (Roll No: {roll_no}) deleted successfully!")
        else:
            print("\n❌ Deletion cancelled!")
    
    def display_all_students(self):
        """Display all students"""
        print("\n" + "="*50)
        print("ALL STUDENTS")
        print("="*50)
        
        with open(self.filename, 'r') as file:
            reader = csv.reader(file)
            header = next(reader)
            records = list(reader)
            
            if not records:
                print("\n📭 No students found in the database!")
                return
            
            print(f"\n{'Roll No':<12} {'Name':<20} {'Marks':<8} {'Grade':<6} {'Date Added':<20}")
            print("-" * 75)
            
            for row in records:
                if row:
                    print(f"{row[0]:<12} {row[1]:<20} {row[2]:<8} {row[3]:<6} {row[4]:<20}")
            
            print(f"\n📊 Total Students: {len(records)}")
    
    def display_student(self, roll_no):
        """Display a single student's details"""
        student = self.search_by_roll_number(roll_no, display=False)
        if student:
            print("\n" + "="*50)
            print("STUDENT DETAILS")
            print("="*50)
            print(f"Roll Number: {student[0]}")
            print(f"Name: {student[1]}")
            print(f"Marks: {student[2]}")
            print(f"Grade: {student[3]}")
            print(f"Date Added: {student[4]}")
            print("="*50)
    
    def get_statistics(self):
        """Display statistics about students"""
        print("\n" + "="*50)
        print("STATISTICS")
        print("="*50)
        
        with open(self.filename, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            records = list(reader)
            
            if not records:
                print("\n📭 No data available!")
                return
            
            marks_list = []
            grade_count = {'A+': 0, 'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
            
            for row in records:
                if row:
                    try:
                        marks = float(row[2])
                        marks_list.append(marks)
                        grade_count[row[3]] = grade_count.get(row[3], 0) + 1
                    except:
                        pass
            
            if marks_list:
                print(f"\n📊 Total Students: {len(records)}")
                print(f"📈 Average Marks: {sum(marks_list)/len(marks_list):.2f}")
                print(f"🏆 Highest Marks: {max(marks_list)}")
                print(f"📉 Lowest Marks: {min(marks_list)}")
                
                print("\n📊 Grade Distribution:")
                for grade, count in grade_count.items():
                    if count > 0:
                        percentage = (count / len(records)) * 100
                        print(f"   {grade}: {count} student(s) ({percentage:.1f}%)")
    
    def run(self):
        """Main menu loop"""
        while True:
            print("\n" + "="*50)
            print(" STUDENT MANAGEMENT SYSTEM ")
            print("="*50)
            print("1. ➕ Add Student")
            print("2. 🔍 Search Student")
            print("3. ✏️  Update Student")
            print("4. 🗑️  Delete Student")
            print("5. 📋 Display All Students")
            print("6. 📊 View Statistics")
            print("7. 🚪 Exit")
            print("="*50)
            
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.search_student()
            elif choice == '3':
                self.update_student()
            elif choice == '4':
                self.delete_student()
            elif choice == '5':
                self.display_all_students()
            elif choice == '6':
                self.get_statistics()
            elif choice == '7':
                print("\n👋 Thank you for using Student Management System!")
                print("Goodbye!\n")
                break
            else:
                print("\n❌ Invalid choice! Please enter a number between 1-7.")
            
            input("\nPress Enter to continue...")

# Run the application
if __name__ == "__main__":
    print("\n" + "🎓" * 25)
    print("WELCOME TO STUDENT MANAGEMENT SYSTEM")
    print("🎓" * 25)
    
    sms = StudentManagementSystem()
    sms.run()