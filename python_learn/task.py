# ==========================================
# 1. DATA LAYER (طبقة تخزين البيانات - Lists)
# ==========================================
names = ["Ahmed Ali", "Sara Mohamed"]
emails = ["ahmed@gmail.com", "sara@gmail.com"]
grades = [88.5, 45.0]

print("=" * 40)
print("Welcome to Student Management System".center(40))
print("=" * 40)

# ==========================================
# 2. MAIN APPLICATION LOOP (حلقات التكرار والتحكم)|
# ==========================================
while True:
    print("\n1- Add Student | 2- View Report | 3- Search & Edit | 4- Delete | 5- Exit")
    choice = input("Choose an option (1-5): ").strip()

    # ------------------------------------------
    # OPTION 1: CREATE & VALIDATE (Input + String + If)
    # ------------------------------------------
    if choice == "1":
        # استقبال وتنظيف الاسم
        raw_name = input("Enter Full Name (First Last): ").strip().title()
        
        # التحقق إن الاسم مش فاضي وإن فيه كلمتين على الأقل (split + len)
        if raw_name == "" or len(raw_name.split()) < 2:
            print("Error: Please enter both first and last name!")
            continue  # ارجع لأول القائمة تاني

        # استقبال والتحقق من الإيميل (lower + endswith + in)
        email = input("Enter Gmail: ").strip().lower()
        if not email.endswith("@gmail.com"):
            print("Error: Email must end with @gmail.com")
            continue
        if email in emails:
            print("Error: This email is already registered!")
            continue

        # استقبال الدرجة والتحقق إنها رقم (isdigit / replace + float)
        grade_input = input("Enter Grade (0 - 100): ").strip()
        # بنشيل النقطة العشرية مؤقتاً عشان نتأكد إن الباقي أرقام
        if not grade_input.replace(".", "", 1).isdigit():
            print("Error: Grade must be a valid number!")
            continue

        grade = float(grade_input)
        if grade < 0 or grade > 100:
            print("Error: Grade must be between 0 and 100!")
            continue

        # إضافة البيانات في الـ 3 قوائم بنفس الترتيب (append)
        names.append(raw_name)
        emails.append(email)
        grades.append(grade)
        print(f"Success: {raw_name} added successfully!")

    # ------------------------------------------
    # OPTION 2: READ & ANALYZE (Loops + Enumerate + Zip + Slicing)
    # ------------------------------------------
    elif choice == "2":
        if len(names) == 0:
            print("No students found!")
            continue

        print("\n--- Students Report ---")
        # استخدام enumerate مع zip للمرور على القوائم المتوازية مع ترقيمها
        for idx, (name, email, grade) in enumerate(zip(names, emails, grades), start=1):
            # (0, kero, kero@gmail.com, 80)
            # تحديد التقدير بـ if / elif / else
            if grade >= 85:
                status = "Excellent"
            elif grade >= 50:
                status = "Passed"
            else:
                status = "Failed"

            # استخراج الاسم الأول فقط باستخدام split و Indexing
            first_name = name.split()[0]
            print(f"{idx}. {name} ({first_name}) | {email} | Grade: {grade} -> [{status}]")

        # إحصائيات سريعة باستخدام List Comprehension و Slicing
        passed_students = [n for n, g in zip(names, grades) if g >= 50]
        print("-" * 40)
        print(f"Total Students: {len(names)} | Passed: {len(passed_students)}")
        print(f"Last 2 Added (Slicing): {names[-2:]}")

    # ------------------------------------------
    # OPTION 3: SEARCH & UPDATE (Mutability + index)
    # ------------------------------------------
    elif choice == "3":
        search_email = input("Enter student Gmail to search: ").strip().lower()
        
        if search_email in emails:
            # نجيب مكان الطالب عشان نوصل لباقي بياناته في القوائم التانية
            pos = emails.index(search_email)
            print(f"Found: {names[pos]} - Current Grade: {grades[pos]}")
            
            update = input("Do you want to update the grade? (yes/no): ").strip().lower()
            if update == "yes":
                new_grade = float(input("Enter new grade: "))
                # تعديل مباشر لأن الـ List قابلة للتعديل (Mutable)
                grades[pos] = new_grade
                print("Grade updated successfully!")
        else:
            print("Student not found!")

    # ------------------------------------------
    # OPTION 4: DELETE (pop vs remove)
    # ------------------------------------------
    elif choice == "4":
        del_email = input("Enter student Gmail to delete: ").strip().lower()
        
        if del_email in emails:
            pos = emails.index(del_email)
            # بنستخدم pop(pos) في التلات قوائم عشان نحافظ على تزامن الـ Indexes
            removed_name = names.pop(pos)
            emails.pop(pos)
            grades.pop(pos)
            print(f"Deleted {removed_name} from all records.")
        else:
            print("Email not found!")

    # ------------------------------------------
    # OPTION 5: EXIT (break + else with loop)
    # ------------------------------------------
    elif choice == "5":
        print("Closing system", end="... ")
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please select from 1 to 5.")