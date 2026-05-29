
todo = []

while True:
    print("\n--- MENU ---")
    print("1. Vazifa qo'shish.")
    print("2. Vazifani o'chirish.")
    print("3. Vazifalarni ko'rish.")
    print("4. Chiqish.")
    tanlov = input("Tanlang (1-4): ")
    if tanlov == '1':
        task = input("Yangi vazifani kiriting: ")
        if task.strip(): 
            todo.append(task)
            print("✅ Vazifa qo'shildi!")
        else:
            print("⚠️ Vazifa matni bo'sh bo'lishi mumkin emas.")
    elif tanlov == '2':
        if not todo:
            print("ℹ️ Ro'yxat bo'sh, o'chirish uchun vazifa yo'q.")
            continue
         try:
            num = int(input("O'chiriladigan vazifa raqamini kiriting: "))
            if 0 < num <= len(todo):
                removed = todo.pop(num - 1)
                print(f"🗑️ '{removed}' o'chirildi.")
            else:
                print("❌ Bunday raqamli vazifa mavjud emas.")
        except ValueError:
            print("⚠️ Iltimos, faqat raqam kiriting.")
    elif tanlov == '3':
        if not todo:
              print("ℹ️ Sizning vazifalar ro'yxatingiz bo'sh.")
        else:
            print("\n📋 Sizning vazifalaringiz:")
            for i, task in enumerate(todo, 1):
                print(f'{i}. {task}')
    elif tanlov == '4':
        print("👋 Dastur tugatildi. Xayr!")
        break
    else:
        print("❓ Noto'g'ri tanlov, qaytadan urinib ko'ring.")
