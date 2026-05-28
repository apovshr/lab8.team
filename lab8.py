#__________________________________________________________________
# Частина 1: Програмний код написала Студентка 1 (Тімлід: Литвиненко Анастасія)
#__________________________________________________________________

# Функція для безпечного відкриття файлу з обробкою виняткових ситуацій (ТЗ)
def openn(filename, mode):
    try:
        # Додаємо encoding='utf-8' для коректної роботи з українським текстом
        f = open(filename, mode, encoding='utf-8')
    except IOError: 
        print('File ', filename, 'wasn\'t opened\n')
        return None
    else:
        print('File ', filename, 'was opened!!\n')
        return f

# Функція для запиту прізвища та ім'я і запису у файл  
def inditification(filename):
    lastname = input('\nEnter your last name: ')
    firstname = input('Enter your first name: ')
    filename.write(lastname + ' ' + firstname + '\n\n')

# Функція для додавання питання до файлу
def question(filename):
    question = input('Enter your question: ')
    filename.write('QUESTION: '+ question + '\n\n')

# Назва спільного текстового файлу
f1 = 'lab8_answers_questions.txt'

"""# --- СТАРТ РОБОТИ СТУДЕНТКИ 1 ---
# Створення файлу та внесення першого запитання
f1w = openn(f1, 'w') # 'w' створює новий чистий файл для початку проекту

if f1w != None:
    try:
        inditification(f1w)
        question(f1w)
    except Exception:
        print('Error with making a question')
    else: 
        print('Question was added to the file!')
    finally:
        f1w.close()""" #закоментовуємо для роботи студентки 2

#__________________________________________________________________
# Частина 2: Програмний код дописала Студентка 2 (Литвиненко Анастасія)
#__________________________________________________________________

def answer(filename):
    print('Enter your answer (to finish, press Enter on an empty line): ')
    lines = []
    while True:
        line = input()
        if line == "": 
            break
        lines.append(line)
    
    full_answer = "\n".join(lines)
    filename.write('ANSWER:\n' + full_answer + '\n\n')


# --- СТАРТ РОБОТИ СТУДЕНТКИ 2 ---
# (Перед запуском цієї частини закоментовуємо блок Студентки 1 вище)

f1w = openn(f1, 'a') # 'a' — режим ДОПИСУ в кінець файлу, щоб не стерти Студентку 1

if f1w != None:
     try:
         inditification(f1w)
         answer(f1w)
         question(f1w) # Студентка 2 ставить питання для Студента 3
     except Exception:
         print('Error with editing file')
     else:
         print('\nAnswer and question were added to the file!!')
     finally:
         f1w.close()